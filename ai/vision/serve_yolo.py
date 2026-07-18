import os
import json
import asyncio
import logging
from pathlib import Path
from typing import Optional

import cv2
import numpy as np
from fastapi import FastAPI, UploadFile, File, Query
from fastapi.responses import JSONResponse
import uvicorn

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("vision")

app = FastAPI(title="JOINT VIBES - YOLO Vision")

MODEL_PATH = os.getenv("MODEL_PATH", "/models/yolov8n.engine")
CONF_THRESHOLD = float(os.getenv("CONF_THRESHOLD", "0.5"))
DEVICE = os.getenv("DEVICE", "cuda" if os.path.exists("/usr/local/cuda") else "cpu")

model = None
class_names: dict[int, str] = {}
FX = 500.0
FY = 500.0


COCO_NAMES: dict[int, str] = {
    0: "person", 1: "bicycle", 2: "car", 3: "motorcycle", 5: "bus",
    15: "cat", 16: "dog", 39: "bottle", 41: "cup", 44: "bowl",
    56: "chair", 57: "couch", 58: "potted plant", 59: "bed",
    60: "dining table", 62: "tv", 63: "laptop", 64: "mouse",
    65: "remote", 66: "keyboard", 67: "cell phone",
    73: "book", 74: "clock", 75: "vase",
}


def load_model():
    global model, class_names
    try:
        from ultralytics import YOLO
        model_path = Path(MODEL_PATH)
        if not model_path.exists():
            logger.warning(f"Model not found at {MODEL_PATH}, downloading YOLOv8n...")
            model = YOLO("yolov8n.pt")
        else:
            model = YOLO(str(model_path))

        class_names = model.names if hasattr(model, 'names') else COCO_NAMES
        logger.info(f"YOLO loaded on {DEVICE}: {model_path.name}")
    except ImportError:
        logger.warning("ultralytics not installed, using fallback detection")
        model = None


def estimate_distance(bbox_width: float, known_width_m: float = 0.5) -> float:
    if bbox_width < 1:
        return -1.0
    return (known_width_m * FX) / bbox_width


@app.on_event("startup")
async def startup():
    load_model()


@app.get("/health")
async def health():
    return {"status": "ok", "model": str(MODEL_PATH), "device": DEVICE}


@app.post("/detect")
async def detect(
    image: UploadFile = File(...),
    confidence: float = Query(default=0.5, ge=0.0, le=1.0),
):
    contents = await image.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if img is None:
        return JSONResponse({"error": "invalid image"}, status_code=400)

    h, w = img.shape[:2]

    if model is None:
        return JSONResponse({"detections": [], "width": w, "height": h})

    results = model(img, conf=confidence, verbose=False)[0]
    detections = []

    for box in results.boxes:
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        conf = float(box.conf[0])
        cls_id = int(box.cls[0])
        name = class_names.get(cls_id, f"class_{cls_id}")
        bbox_w = x2 - x1
        distance = estimate_distance(bbox_w)

        detections.append({
            "name": name,
            "class_id": cls_id,
            "confidence": round(conf, 4),
            "x_min": round(x1, 1),
            "y_min": round(y1, 1),
            "x_max": round(x2, 1),
            "y_max": round(y2, 1),
            "distance": round(distance, 2),
        })

    return JSONResponse({
        "detections": detections,
        "width": w,
        "height": h,
        "count": len(detections),
    })


@app.post("/detect_room")
async def detect_room(image: UploadFile = File(...)):
    contents = await image.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    detections_resp = await detect(image=None, confidence=CONF_THRESHOLD)

    furniture_count = sum(
        1 for d in detections_resp.get("detections", [])
        if d["class_id"] in {56, 57, 58, 59, 60, 62, 73, 74, 75}
    )
    person_count = sum(
        1 for d in detections_resp.get("detections", [])
        if d["class_id"] == 0
    )
    hazard_detected = any(
        d["name"] in ("fire", "smoke")
        for d in detections_resp.get("detections", [])
    )

    return JSONResponse({
        "room_type": "indoor",
        "furniture_count": furniture_count,
        "person_count": person_count,
        "hazard": hazard_detected,
        "item_count": len(detections_resp.get("detections", [])),
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8001"))
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")
