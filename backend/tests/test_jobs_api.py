from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import get_db

class FakeSession:

    def add(self, job):
        self.job = job

    def commit(self):
        pass

    def refresh(self, job):
        job.id = 101
        job.created_at = datetime.now(timezone.utc)
        job.updated_at = job.created_at


@pytest.fixture
def client_with_fake_db():
    fake_db = FakeSession()

    def override_get_db():
        yield fake_db

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            yield client, fake_db
    finally:
        app.dependency_overrides.pop(get_db, None)


def test_create_job_success(client_with_fake_db):
    client, fake_db = client_with_fake_db

    response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "company": "ABC Tech",
            "description": "Looking for a Python developer.",
            "location": "Remote",
            "job_url": "https://example.com/jobs/1"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] == 101
    assert data["title"] == "Python Developer"
    assert data["company"] == "ABC Tech"
    assert data["source"] == "manual"

    assert fake_db.job.title == "Python Developer"


def test_create_job_rejects_empty_title(client_with_fake_db):
    client, _ = client_with_fake_db

    response = client.post(
        "/jobs/",
        json={
            "title": "",
            "company": "ABC Tech",
            "description": "Looking for a Python developer."
        }
    )

    assert response.status_code == 422