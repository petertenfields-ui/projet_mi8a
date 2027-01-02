# TODO:make a websocket connection to get data to fastapi
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import re
import os
import json
from server.database import init_db, add_sound
import asyncio 
from server.audio.control import controller
router = APIRouter()
connections: set[WebSocket] = set()

@router.websocket("/ws/audio")
async def receive_audio(websocket: WebSocket) -> None :
    '''Envoi de l'audio aux clients connectés.'''
    await websocket.accept()
    print("audio connect")
    try:
        while True:
            data = await websocket.receive_json()
            print("audio received")
            disconnected = []
            for browser in connections: # Broadcast vers les clients connectés
                try:
                    await browser.send_json(data)
                except Exception:
                    print("browser sisconnect")
                    disconnected += [browser]
            for browser in disconnected:
                connections.discard(browser)
    except WebSocketDisconnect:
        print("Disconnected")


@router.websocket("/ws/visual")
async def visualisation(websocket: WebSocket) -> None :
    '''Connexion visuel + start/stop audio.'''
    await websocket.accept()
    connections.add(websocket)
    print("brosw connected")
    try:
        while True:
            start = await websocket.receive_text()
            print(repr(start))
            print(start=="start")
            if start == "start":
                await controller.start()
                print("hello")
            elif start == "stop":
                await controller.stop()
                 
    except WebSocketDisconnect:
        print("brows disconnected")
        connections.discard(websocket)


def process_name(name) -> str :
    '''Formatage du nom en slug.'''
    name = name.strip().lower()
    name = re.sub(r"[^a-z0-9\s-]", "", name)
    return re.sub(r"\s+", "-", name)


def save_json(rec_name, rec_data) -> str :
    '''Sauvegarde JSON.'''
    os.makedirs("recordings", exist_ok=True)
    filename = f"{process_name(rec_name)}.json"
    filepath = os.path.join("recordings", filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(rec_data, f)
    return filepath


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket) -> None :
    '''Enregistrement (start/data/save) + BDD.'''
    print("check")
    await websocket.accept()
    observations = []
    recording_name = ""
    try:
        while True:
            message = await websocket.receive_json()
            
            if message["type"] == "start":
                recording_name = message["name"]
                observations = []
            elif message["type"] == "data":
                print("data added")
                observations.append(message["content"])
            elif message["type"] == "save":
                duration = message["duration"]
                observations = message["observations"]
                recording_name = message["name"]
                data = {
                    "name": recording_name,
                    "duration": duration,
                    "observations": observations
                }
                filepath = save_json(recording_name, data)
                add_sound(nom_fichier=recording_name,
                          duree=duration, chemin_json=filepath)
                await websocket.send_json({
                    "success": "success",
                    "filepath": filepath
                })
    except WebSocketDisconnect:
        print("browser disconnected")
