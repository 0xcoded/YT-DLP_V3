from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes import router

app = FastAPI(title="YouTube MP3 Downloader")

app.include_router(router)

app.mount("/downloads", StaticFiles(directory="downloads"), name="downloads")
