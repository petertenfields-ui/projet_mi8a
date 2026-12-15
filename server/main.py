import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from server.api.websocket import router as websocket_router
from pathlib import Path
from server.database import init_db
from contextlib import asynccontextmanager
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR/"templates"))
@asynccontextmanager
async def lifespan(app : FastAPI):
    init_db()
    yield
app = FastAPI(lifespan=lifespan)
app.include_router(websocket_router)
app.mount("/static", StaticFiles(directory=str(BASE_DIR/"static")), name="static")
@app.get("/")
async def hello(request:Request):
    return templates.TemplateResponse(
        request = request,
        name = "index.html",
        context = {
            "title": "Visualisation",
            "user":{"username":"Machin"}
        }
        )
if __name__ == "__main__":
    uvicorn.run(app)