from celery import Celery
import yt_dlp
import os

celery = Celery(
    "tasks",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0"
)

@celery.task(bind=True)
def download_task(self, job_id, url, is_playlist=False):
    try:
        base_path = f"downloads/{job_id}"
        os.makedirs(base_path, exist_ok=True)

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": f"{base_path}/%(title)s.%(ext)s",
            "noplaylist": not is_playlist,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

    except Exception as e:
        print(f"ERROR: {e}")
