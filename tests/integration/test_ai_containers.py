"""Integration tests for AI containers (HTTP endpoints).

These tests assume the containers are running locally on development ports.
"""

import httpx
import pytest

VISION_URL = "http://localhost:8001"
AUDIO_URL = "http://localhost:8002"
VLM_URL = "http://localhost:8003"


@pytest.mark.skipif(not httpx.get(VISION_URL + "/health").status_code == 200, reason="vision not running")
def test_vision_health():
    resp = httpx.get(VISION_URL + "/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_vision_detects_nothing_on_empty():
    # Just verify the endpoint exists and returns valid JSON
    try:
        resp = httpx.post(VISION_URL + "/detect", files={"image": ("empty.jpg", b"", "image/jpeg")})
        assert resp.status_code in (200, 400)
    except httpx.ConnectError:
        pytest.skip("vision container not running")


def test_audio_health():
    try:
        resp = httpx.get(AUDIO_URL + "/health")
        assert resp.status_code == 200
    except httpx.ConnectError:
        pytest.skip("audio container not running")


def test_vlm_health():
    try:
        resp = httpx.get(VLM_URL + "/health")
        assert resp.status_code == 200
    except httpx.ConnectError:
        pytest.skip("vlm container not running")
