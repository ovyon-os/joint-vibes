FROM python:3.11-slim

RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*
RUN pip3 install --no-cache-dir \
    openai-whisper \
    torch --index-url https://download.pytorch.org/whl/cpu
RUN pip3 install --no-cache-dir numpy paho-mqtt

COPY serve_whisper.py /app/
WORKDIR /app
CMD ["python3", "serve_whisper.py"]
