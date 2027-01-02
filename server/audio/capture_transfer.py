import asyncio
import sounddevice as sd
import json
import websockets
from .analyse import analyse_audio
from .son_test import get_usb_mic_config
BLOCK_SIZE = 2048
SERVER_URL = "ws://127.0.0.1:8000/ws/audio"
audio_queue = asyncio.Queue(maxsize = 10)

#TODO:implementer la connection gpio qui va dire à tout de se lancer
# on recupere les infos du micro et on prepare la liste vide pour stocker les audio
usb_device_index, SAMPLE_RATE = get_usb_mic_config()
recording = False
def audio_callback(indata, _frames, _time_info, _status):
    # on garde une copie du bloc sinon ca s'ecrase a chaque tour
    audio = indata[:, 0].copy()

    features = analyse_audio(audio, sample_size = SAMPLE_RATE)
    chunk = {
        "smp_rate": SAMPLE_RATE,
        "samples":features
    }
    loop.call_soon_threadsafe(put_chunk, chunk)

def put_chunk(chunk):
    if audio_queue.full():
        try:
            audio_queue.get_nowait()
            audio_queue.task_done()
        except asyncio.QueueEmpty:
            pass
    audio_queue.put_nowait(chunk)

async def prod():
    global loop
    loop = asyncio.get_running_loop()
    with sd.InputStream(
        device=usb_device_index,
        samplerate=SAMPLE_RATE,
        channels=1,
        blocksize=BLOCK_SIZE,
        callback=audio_callback
    ):
        await asyncio.Event().wait()

async def sending():
    async with websockets.connect(uri = SERVER_URL) as websocket:
        print("connceté fastapi")
        while True:
            chunk = await audio_queue.get()
            try:
                await websocket.send(json.dumps(chunk))
            finally:
                audio_queue.task_done()
async def main():
    async with asyncio.TaskGroup() as group:
        group.create_task(prod())
        group.create_task(sending())
"""
if __name__ == "__main__":
    asyncio.run(main())
"""
