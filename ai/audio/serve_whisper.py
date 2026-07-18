import os
import json
import tempfile
import logging
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, UploadFile, File, Form, Query
from fastapi.responses import JSONResponse, Response
import uvicorn
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("audio")

app = FastAPI(title="JOINT VIBES - Whisper Audio")

MODEL_SIZE = os.getenv("WHISPER_MODEL", "base")
DEVICE = os.getenv("DEVICE", "cpu")
COMPUTE_TYPE = os.getenv("COMPUTE_TYPE", "float32")

model = None
available_languages = {
    "fr": "French", "en": "English", "de": "German",
    "es": "Spanish", "it": "Italian", "pt": "Portuguese",
    "nl": "Dutch", "ar": "Arabic", "zh": "Chinese", "ja": "Japanese",
}


def load_model():
    global model
    try:
        import whisper
        logger.info(f"Loading Whisper {MODEL_SIZE} on {DEVICE}...")
        model = whisper.load_model(MODEL_SIZE, device=DEVICE)
        logger.info("Whisper loaded")
    except ImportError:
        logger.warning("openai-whisper not installed, using fallback")
        model = None


@app.on_event("startup")
async def startup():
    load_model()


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "model": f"whisper-{MODEL_SIZE}",
        "device": DEVICE,
    }


@app.post("/transcribe")
async def transcribe(
    audio: UploadFile = File(...),
    language: str = Query(default="fr", max_length=5),
    task: str = Query(default="transcribe", pattern="^(transcribe|translate)$"),
):
    if model is None:
        return JSONResponse({"text": "", "error": "model not loaded"}, status_code=503)

    contents = await audio.read()

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp.write(contents)
        tmp_path = tmp.name

    try:
        result = model.transcribe(
            tmp_path,
            language=language if language != "auto" else None,
            task=task,
            fp16=(DEVICE == "cuda"),
            temperature=0.0,
            compression_ratio_threshold=2.4,
            logprob_threshold=-1.0,
            no_speech_threshold=0.6,
            condition_on_previous_text=False,
        )

        segments = []
        for seg in result.get("segments", []):
            segments.append({
                "start": round(seg["start"], 2),
                "end": round(seg["end"], 2),
                "text": seg["text"].strip(),
            })

        lang = result.get("language", language)

        return JSONResponse({
            "text": result["text"].strip(),
            "language": lang,
            "language_name": available_languages.get(lang, lang),
            "segments": segments,
            "duration": round(result.get("segments", [{}])[-1].get("end", 0), 2) if segments else 0,
            "no_speech_prob": round(
                result.get("segments", [{}])[0].get("no_speech_prob", 0.0)
                if result.get("segments")
                else 0.0,
                4,
            ),
        })

    except Exception as e:
        logger.error(f"Transcription error: {e}")
        return JSONResponse({"error": str(e)}, status_code=500)
    finally:
        os.unlink(tmp_path)


@app.post("/tts")
async def text_to_speech(
    text: str = Form(...),
    language: str = Form(default="fr"),
):
    try:
        import torch
        from transformers import BarkModel, AutoProcessor

        model_name = f"suno/bark-small"
        device = torch.device(DEVICE)

        processor = AutoProcessor.from_pretrained(model_name)
        tts_model = BarkModel.from_pretrained(model_name).to(device)

        voice_preset_map = {
            "fr": "v2/fr_speaker_6",
            "en": "v2/en_speaker_6",
            "de": "v2/de_speaker_6",
            "es": "v2/es_speaker_6",
        }
        voice_preset = voice_preset_map.get(language, "v2/fr_speaker_6")

        inputs = processor(
            text,
            voice_preset=voice_preset,
            return_tensors="pt",
        ).to(device)

        with torch.no_grad():
            audio_array = tts_model.generate(**inputs, do_sample=True)

        audio_np = audio_array.cpu().numpy().squeeze()

        import io
        import scipy.io.wavfile as wav

        buf = io.BytesIO()
        wav.write(buf, 22050, audio_np.astype(np.float32))
        buf.seek(0)

        return Response(
            content=buf.read(),
            media_type="audio/wav",
            headers={
                "X-Duration-Seconds": str(len(audio_np) / 22050),
                "X-Language": language,
            },
        )

    except ImportError:
        return JSONResponse({"error": "TTS dependencies not installed"}, status_code=501)
    except Exception as e:
        logger.error(f"TTS error: {e}")
        return JSONResponse({"error": str(e)}, status_code=500)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8002"))
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")
