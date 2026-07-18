FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY ai/vlm/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ai/vlm/serve_phi3v.py ./serve.py

ENV VLM_MODEL=microsoft/Phi-3-vision-128k-instruct
ENV DEVICE=auto
ENV PORT=8003
EXPOSE 8003

CMD ["python", "serve.py"]
