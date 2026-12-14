
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import get_db
from app.models.job import Job


class FakeQuery:

    def __init__(self, jobs):
        self.jobs = jobs

    def filter_by(self, **kwargs):
        self.jobs = [
            job for job in self.jobs
            if all(getattr(job, key) == value for key, value in kwargs.items())
        ]
        return self

    def order_by(self, *args):
        return self

    def offset(self, value):
        self.jobs = self.jobs[value:]
        return self

    def limit(self, value):
        self.jobs = self.jobs[:value]
        return self

    def all(self):
        return self.jobs

    def first(self):
        return self.jobs[0] if self.jobs else None


class FakeSession:

    def __init__(self):
        self.jobs = []
        self.job = None

    def add(self, job):
        self.job = job
        self.jobs.append(job)

    def commit(self):
        pass

    def refresh(self, job):
        job.id = 101
        job.created_at = datetime.now(timezone.utc)
        job.updated_at = job.created_at

    def query(self, model):
        return FakeQuery(self.jobs)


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


def make_fake_job(job_id, title):
    now = datetime.now(timezone.utc)

    return Job(
        id=job_id,
        title=title,
        company="ABC Tech",
        description="Looking for a developer.",
        location="Remote",
        job_url=None,
        source="manual",
        created_at=now,
        updated_at=now
    )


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


def test_get_jobs_returns_all_jobs(client_with_fake_db):
    client, fake_db = client_with_fake_db

    fake_db.jobs.extend([
        make_fake_job(1, "Python Developer"),
        make_fake_job(2, "Frontend Developer")
    ])

    response = client.get("/jobs/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert data[0]["title"] == "Python Developer"
    assert data[1]["title"] == "Frontend Developer"


def test_get_jobs_supports_pagination(client_with_fake_db):
    client, fake_db = client_with_fake_db

    fake_db.jobs.extend([
        make_fake_job(1, "Python Developer"),
        make_fake_job(2, "Frontend Developer"),
        make_fake_job(3, "Automation Engineer")
    ])

    response = client.get("/jobs/?skip=1&limit=1")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Frontend Developer"


def test_get_jobs_rejects_invalid_pagination(client_with_fake_db):
    client, _ = client_with_fake_db

    response = client.get("/jobs/?skip=-1")

    assert response.status_code == 422


def test_get_job_by_id(client_with_fake_db):
    client, fake_db = client_with_fake_db

    fake_db.jobs.append(
        make_fake_job(101, "Python Developer")
    )

    response = client.get("/jobs/101")

    assert response.status_code == 200
    assert response.json()["id"] == 101
    assert response.json()["title"] == "Python Developer"


def test_get_job_returns_404_when_missing(client_with_fake_db):
    client, _ = client_with_fake_db

    response = client.get("/jobs/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"


def test_create_job_rejects_duplicate(client_with_fake_db):
    client, fake_db = client_with_fake_db

    fake_db.jobs.append(
        make_fake_job(1, "Python Developer")
    )

    response = client.post(
        "/jobs/",
        json={
            "title": " python   developer ",
            "company": " abc tech ",
            "description": "Looking for a Python developer.",
            "location": " remote ",
            "job_url": "https://example.com/jobs/2"
        }
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "This job already exists."
    assert len(fake_db.jobs) == 1


def test_create_job_allows_different_location(client_with_fake_db):
    client, fake_db = client_with_fake_db

    fake_db.jobs.append(
        make_fake_job(1, "Python Developer")
    )

    response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "company": "ABC Tech",
            "description": "Looking for a Python developer.",
            "location": "Bengaluru"
        }
    )

    assert response.status_code == 201
    assert len(fake_db.jobs) == 2


def test_create_job_allows_different_company(client_with_fake_db):
    client, fake_db = client_with_fake_db

    fake_db.jobs.append(
        make_fake_job(1, "Python Developer")
    )

    response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "company": "Different Tech",
            "description": "Looking for a Python developer.",
            "location": "Remote"
        }
    )

    assert response.status_code == 201
    assert len(fake_db.jobs) == 2

