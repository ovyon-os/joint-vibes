FROM nvcr.io/nvidia/l4t-jetpack:r35.4.1

RUN pip3 install --no-cache-dir \
    torch torchvision --index-url https://download.pytorch.org/whl/cpu
RUN pip3 install --no-cache-dir \
    onnxruntime-gpu \
    opencv-python \
    numpy \
    rclpy

COPY serve_yolo.py /app/
WORKDIR /app
CMD ["python3", "serve_yolo.py"]
