
from fastapi.testclient import TestClient

from app.main import app
from app.core.config import settings


client = TestClient(app)


def test_root_endpoint_status():
    response = client.get("/")

    assert response.status_code == 200


def test_root_endpoint_message():
    response = client.get("/")

    assert response.json() == {
        "message": "AI Job Search & Application Assistant API is running"
    }


def test_health_endpoint_status():
    response = client.get("/health")

    assert response.status_code == 200


def test_health_endpoint_response():
    response = client.get("/health")

    assert response.json() == {
        "status": "healthy",
        "environment": settings.environment
    }
