import asyncio
import json
import websockets
from audio.analyse import analyse_audio
import time
#TODO : combiner analyse et audio pour envoyer le JSON
"""
With I2S:
"""
CHUNK_SIZE = 2048
SERVER_URL = 'ws://127.0.0.1:8000/ws/audio'
async def main():
    with open('audio_record.json', 'r') as f:
        for line in f:
            d = json.loads(line)
            features = d["samples"]
            sample_rate = d["smp_rate"]
            async with websockets.connect(uri = SERVER_URL) as websocket:
                """
                assuming the output of the audio analysis is gonna be of the form: 
                {
                'amplitude':float,
                'treble':float,
                'bass':float,
                'mid':float,
                etc
                }
                """
                print("Connecté fastapi")
                start_time = time.perf_counter()
                await websocket.send(json.dumps(features))
                print("Sent",features)
                duration = CHUNK_SIZE / sample_rate
                elapsed = time.perf_counter() - start_time
                
                await asyncio.sleep(max(0, duration - elapsed))
        

if __name__ == '__main__':
    asyncio.run(main())