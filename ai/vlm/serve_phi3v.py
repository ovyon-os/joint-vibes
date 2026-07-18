import os
import base64
import logging
from io import BytesIO
from typing import List, Optional

from fastapi import FastAPI, UploadFile, File, Form, Query
from fastapi.responses import JSONResponse
from PIL import Image
import uvicorn
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("vlm")

app = FastAPI(title="JOINT VIBES - Phi-3 Vision")

MODEL_ID = os.getenv("VLM_MODEL", "microsoft/Phi-3-vision-128k-instruct")
DEVICE = os.getenv("DEVICE", "auto")
MAX_NEW_TOKENS = int(os.getenv("MAX_NEW_TOKENS", "256"))

model = None
processor = None


def load_model():
    global model, processor
    try:
        from transformers import AutoModelForCausalLM, AutoProcessor
        import torch

        logger.info(f"Loading Phi-3 Vision on {DEVICE}...")
        device_arg = DEVICE if DEVICE != "auto" else None

        processor = AutoProcessor.from_pretrained(MODEL_ID, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_ID,
            device_map="auto" if DEVICE == "auto" else None,
            torch_dtype=torch.float16,
            trust_remote_code=True,
        )
        if DEVICE != "auto":
            model = model.to(device_arg or "cpu")
        logger.info("Phi-3 Vision loaded")
    except ImportError as e:
        logger.warning(f"Could not load Phi-3 Vision: {e}")
        model = None
        processor = None


@app.on_event("startup")
async def startup():
    load_model()


@app.get("/health")
async def health():
    return {"status": "ok", "model": MODEL_ID, "loaded": model is not None}


@app.post("/describe")
async def describe(
    image: UploadFile = File(...),
    prompt: str = Query(default="Décris ce que tu vois dans cette pièce, en français."),
    max_tokens: int = Query(default=MAX_NEW_TOKENS, ge=16, le=1024),
):
    if model is None or processor is None:
        return JSONResponse({
            "description": "Modèle non chargé",
            "objects": [],
            "hazards": [],
        })

    try:
        contents = await image.read()
        pil_img = Image.open(BytesIO(contents)).convert("RGB")

        messages = [
            {"role": "user", "content": f"<|image_1|>\n{prompt}"},
        ]
        prompt_text = processor.tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        inputs = processor(prompt_text, [pil_img], return_tensors="pt").to(model.device)

        import torch
        with torch.no_grad():
            generate_ids = model.generate(
                **inputs,
                eos_token_id=processor.tokenizer.eos_token_id,
                max_new_tokens=max_tokens,
                temperature=0.3,
                do_sample=True,
            )

        generate_ids = generate_ids[:, inputs["input_ids"].shape[1] :]
        response = processor.batch_decode(
            generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False
        )[0]

        objects = _extract_objects(response)
        hazards = _detect_hazards(response, objects)

        return JSONResponse({
            "description": response.strip(),
            "objects": objects,
            "hazards": hazards,
            "model": MODEL_ID,
        })

    except Exception as e:
        logger.error(f"VLM error: {e}")
        return JSONResponse({"error": str(e)}, status_code=500)


@app.post("/ask")
async def ask(
    image: UploadFile = File(...),
    question: str = Form(...),
    lang: str = Form(default="fr"),
):
    return await describe(image, prompt=question, max_tokens=MAX_NEW_TOKENS)


KNOWN_OBJECTS = {
    "personne", "bouteille", "tasse", "livre", "canapé", "chaise", "table",
    "lit", "ordinateur", "téléphone", "télévision", "vase", "plante", "chat", "chien",
    "portable", "clavier", "souris", "assiette", "bol", "horloge",
}


def _extract_objects(text: str) -> List[str]:
    lower = text.lower()
    found = []
    for obj in KNOWN_OBJECTS:
        if obj in lower:
            found.append(obj)
    return found


def _detect_hazards(text: str, objects: List[str]) -> List[str]:
    lower = text.lower()
    hazards = []
    for word in ["feu", "fumée", "fumee", "flamme", "inondation", "eau", "cable", "câble"]:
        if word in lower:
            hazards.append(word)
    if "personne" in objects and "tomber" in lower:
        hazards.append("chute_personne")
    return hazards


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8003"))
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")
