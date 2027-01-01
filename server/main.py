import uvicorn
from fastapi import FastAPI, Request, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from server.api.websocket import router as websocket_router
from pathlib import Path
from server.database import init_db, count_sounds, get_sound, list_sound, DB_PATH
from contextlib import asynccontextmanager
from server.audio.control import controller
from server.audio.gpio_button import setup_button
import asyncio
import json
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR/"templates"))
@asynccontextmanager
async def lifespan(app : FastAPI):
    '''Initialise BDD, bouton GPIO et contrôleur audio, puis nettoie à l'arrêt.'''
    task = asyncio.create_task(controller.wait())
    app.state.audio_controller = controller
    init_db()
    button = setup_button(controller.request_toggle)
    yield
    if button:
        button.close()
    task.cancel()
    await controller.stop()
    
app = FastAPI(lifespan=lifespan)
app.include_router(websocket_router)
app.mount("/static", StaticFiles(directory=str(BASE_DIR/"static")), name="static")
@app.get("/")
async def hello(request:Request):
    '''Affiche la page d'accueil.'''
    return templates.TemplateResponse(
        request = request,
        name = "index.html",
        context = {
            "title": "Visualisation",
            "user": {"username":"Machin"}
        }
    )
@app.get("/api/recordings")
async def recordings(request:Request):
    '''Liste les enregistrements avec leurs observations JSON.'''
    print("DB_PATH:",DB_PATH)
    sounds = list_sound()
    for i in range(len(sounds)):
        with open(sounds[i][4],"r") as json_record:
            data = json.load(json_record)
            sounds[i] = sounds[i] + (data["observations"],)

    return {
        "count":count_sounds(),
        "recordings":[
            {
                "id": sound[0],
                "name": sound[1],
                "date": sound[2],
                "duration": sound[3],
                "json_path": sound[4],
                "observations": sound[5]
            }
            for sound in sounds
        ]
    }
@app.get("/api/recordings/{sound_id}")
async def recording_detail(sound_id:int):
    '''Retourne un enregistrement et ses observations (404 si absent).'''
    sound = get_sound(sound_id)
    print("is this represented?", sound)
    if sound is None:
        raise HTTPException(status_code = 404, detail = "recording not found")
    with open(sound[4],'r') as json_file:
        data = json.load(json_file)
        sound = sound + (data["observations"],)
    return {
        "id" : sound[0],
        "name" : sound[1],
        "date": sound[2],
        "duration":sound[3],
        "json_path":sound[4],
        "observations":sound[5]
    }
if __name__ == "__main__":
    uvicorn.run(app)
