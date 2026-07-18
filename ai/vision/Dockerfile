FROM nvcr.io/nvidia/l4t-tensorrt:r8.6.2-runtime AS base
FROM python:3.11-slim AS base-cpu

FROM base-cpu AS final
ARG TARGETPLATFORM

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx libglib2.0-0 libsm6 libxext6 libxrender-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY ai/vision/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ai/vision/serve_yolo.py ./serve.py

ENV MODEL_PATH=/models/yolov8n.pt
ENV CONF_THRESHOLD=0.5
ENV PORT=8001
EXPOSE 8001

CMD ["python", "serve.py"]
