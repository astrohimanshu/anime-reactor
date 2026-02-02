from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
SOUNDS_DIR = os.path.join(BASE_DIR, "sounds")

@app.get("/")
def health():
    return {"status": "anime-reactor running 🎌"}

@app.post("/react")
async def react(audio: UploadFile = File(...)):
    # POC: ignore input, always return same sound
    sound_path = os.path.join(SOUNDS_DIR, "reaction_1.wav")

    return FileResponse(
        sound_path,
        media_type="audio/wav",
        filename="reaction.wav"
    )