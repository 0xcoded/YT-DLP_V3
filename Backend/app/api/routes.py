from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from app.worker.tasks import download_task
from app.core.auth import get_current_user, login
import uuid
import os
from urllib.parse import urlparse

# ✅ Router SIEMPRE arriba
router = APIRouter()


# 🔐 LOGIN
@router.post("/login")
def login_route(form_data: OAuth2PasswordRequestForm = Depends()):
    return login(form_data)


# 📦 Modelo request
class JobRequest(BaseModel):
    url: str
    is_playlist: bool = False


# 🔍 Validación URL YouTube
def is_valid_youtube(url: str):
    domain = urlparse(url).netloc
    return "youtube.com" in domain or "youtu.be" in domain


# 🚀 Crear job
@router.post("/jobs")
def create_job(
    data: JobRequest,
    user: str = Depends(get_current_user)  # 🔥 JWT correcto aquí
):
    if not is_valid_youtube(data.url):
        raise HTTPException(status_code=400, detail="Invalid YouTube URL")

    job_id = str(uuid.uuid4())

    # async task
    download_task(job_id, data.url, data.is_playlist)

    return {
        "job_id": job_id,
        "status_url": f"/jobs/{job_id}"
    }


# 📊 Estado del job
@router.get("/jobs/{job_id}")
def get_status(job_id: str):
    path = f"downloads/{job_id}"

    if not os.path.exists(path):
        return {"status": "processing"}

    return {
        "status": "done",
        "download_url": f"http://localhost:8000/downloads/{job_id}/"
    }