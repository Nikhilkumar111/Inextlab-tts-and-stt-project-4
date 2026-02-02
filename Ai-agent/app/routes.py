# from fastapi import APIRouter, UploadFile, File, HTTPException
# from app.deepgram_client import deepgram

# router = APIRouter()

# @router.post("/speech-to-text")
# async def speech_to_text(file: UploadFile = File(...)):
#     try:
#         audio_bytes = await file.read()

#         if not audio_bytes:
#             raise HTTPException(status_code=400, detail="Empty audio file")

#         response = deepgram.listen.v1.media.transcribe_file(
#             request=audio_bytes,
#             model="nova-3"
#         )

#         transcript = response.results.channels[0].alternatives[0].transcript

#         return {
#             "success": True,
#             "text": transcript
#         }

#     except Exception as e:
#         print("Deepgram Error:", e)
#         raise HTTPException(status_code=500, detail=str(e))






from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from app.deepgram_client import deepgram
import uuid
import os
# import tempfile

router = APIRouter()

# ======================
# 🎤 SPEECH → TEXT
# ======================
@router.post("/speech-to-text")
async def speech_to_text(file: UploadFile = File(...)):
    try:
        audio_bytes = await file.read()

        if not audio_bytes:
            raise HTTPException(status_code=400, detail="Empty audio file")

        response = deepgram.listen.v1.media.transcribe_file(
            request=audio_bytes,
            model="nova-3"
        )

        transcript = response.results.channels[0].alternatives[0].transcript

        return {
            "success": True,
            "text": transcript
        }

    except Exception as e:
        print("STT Error:", e)
        raise HTTPException(status_code=500, detail=str(e))


# ======================
# 🔊 TEXT → SPEECH
# ======================
# ======================
# 🔊 TEXT → SPEECH
# ======================
# 🔊 TEXT → SPEECH
@router.post("/text-to-speech")
async def text_to_speech(payload: dict):
    try:
        text = payload.get("text")
        if not text:
            raise HTTPException(status_code=400, detail="Text is required")

        # Deepgram TTS generator (v5)
        audio_generator = deepgram.speak.v1.audio.generate(
            text=text,
            model="aura-2-asteria-en"
        )

        # Permanent folder to store TTS files
        TTS_FOLDER = "tts_outputs"
        os.makedirs(TTS_FOLDER, exist_ok=True)

        # Unique filename
        filename = f"tts_{uuid.uuid4()}.mp3"
        file_path = os.path.join(TTS_FOLDER, filename)

        # Write audio chunks to file
        with open(file_path, "wb") as f:
            for chunk in audio_generator:
                f.write(chunk)

        # Return the file for download
        return FileResponse(
            path=file_path,
            media_type="audio/mpeg",
            filename=filename
        )

    except Exception as e:
        print("TTS Error:", e)
        raise HTTPException(status_code=500, detail=str(e))
