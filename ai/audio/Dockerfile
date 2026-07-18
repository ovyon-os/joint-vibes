FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY ai/audio/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ai/audio/serve_whisper.py ./serve.py

ENV WHISPER_MODEL=base
ENV DEVICE=cpu
ENV PORT=8002
EXPOSE 8002

CMD ["python", "serve.py"]
