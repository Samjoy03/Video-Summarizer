from fastapi import FastAPI
from pydantic import BaseModel

from downloader import download_audio
from transcriber import transcribe_audio
from summarizer import summarize_text

app = FastAPI()

class VideoRequest(BaseModel):
    url:str

@app.post("/analyze")
def analyze_video(video:VideoRequest):
    audio_path = download_audio(video.url)
    transcript = transcribe_audio(audio_path)
    summary = summarize_text(transcript)
    return {
        "transcript":transcript,
        "summary":summary
    }

