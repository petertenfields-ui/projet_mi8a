import asyncio
import websockets
import json
import math
import time
import numpy as np
from server.audio import analyse_audio
SERVER_URL = 'ws://127.0.0.1:8000/ws/audio'
CHUNK_SIZE = 2048
async def main():
    '''Envoie des features audio (ici sur du bruit généré) vers FastAPI en temps réel.'''
    with open('tests/audio_record.json', 'r') as f:
        d = json.load(f)
    rng = np.random.default_rng()
    randomstuffgo = rng.random(CHUNK_SIZE*10)*rng.choice([-1,1], CHUNK_SIZE*10)
    #samples = d["audio"]
    samples = randomstuffgo
    sample_rate = d["smp_rate"]
    async with websockets.connect(SERVER_URL) as websocket:
        print("Connecté fastapi")
        for start in range(0, len(samples) - CHUNK_SIZE + 1, CHUNK_SIZE):
            chunk = samples[start:start + CHUNK_SIZE]
            start_time = time.perf_counter()
            features = analyse_audio(chunk, sample_rate)
            await websocket.send(json.dumps(features))
            print("Sent",features)
            duration = CHUNK_SIZE / sample_rate
            elapsed = time.perf_counter() - start_time
            # Cadence l'envoi pour respecter la durée réelle du chunk
            await asyncio.sleep(max(0, duration - elapsed))
#asyncio.run(main())
