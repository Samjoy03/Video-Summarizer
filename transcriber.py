import os

os.environ["PATH"] += os.pathsep + r"C:\Users\samue\AppData\Local\Microsoft\WinGet\Links"

import whisper
from downloader import download_audio
model = whisper.load_model("base")


def transcribe_audio(audio_path):
    print(audio_path)
    result = model.transcribe(audio_path)
    print("------Transcribing Text-----")
    print(result)
    return result["text"]


