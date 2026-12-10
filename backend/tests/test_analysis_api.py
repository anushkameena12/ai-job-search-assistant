
from datetime import datetime, timezone
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import get_db
from app.models.job import Job
from app.models.job_analysis import JobAnalysis
from app.integrations.gemini import GeminiAnalysisError


class FakeQuery:
    def __init__(self, data):
        self.data = data
        self.filters = {}

    def filter_by(self, **kwargs):
        self.filters.update(kwargs)
        return self

    def first(self):
        for item in self.data:
            if all(
                getattr(item, key) == value
                for key, value in self.filters.items()
            ):
                return item
        return None


class FakeSession:
    def __init__(self):
        self.jobs = [
            Job(
                id=3,
                title="Python Developer Intern",
                company="Example Tech",
                description="Python and FastAPI developer"
            )
        ]
        self.analyses = []
        self.next_id = 1

    def query(self, model):
        if model == Job:
            return FakeQuery(self.jobs)
        if model == JobAnalysis:
            return FakeQuery(self.analyses)
        raise ValueError("Unexpected model")

    def add(self, item):
        self.analyses.append(item)

    def commit(self):
        pass

    def refresh(self, item):
        if item.id is None:
            item.id = self.next_id
            self.next_id += 1

        if item.analyzed_at is None:
            item.analyzed_at = datetime.now(timezone.utc)


@pytest.fixture
def setup_client():
    fake_db = FakeSession()

    def override_get_db():
        yield fake_db

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        yield client, fake_db

    app.dependency_overrides.clear()


def sample_analysis(role_title="Python Developer"):
    from app.schemas.job_analysis import JobAnalysisData

    return JobAnalysisData(
        role_title=role_title,
        role_category="Software Development",
        required_skills=["Python", "FastAPI"],
        preferred_skills=["PostgreSQL"],
        experience_requirement="0-1 years",
        responsibilities=["Build APIs"],
        employment_type="Full-time",
        work_arrangement="Remote",
        location="Remote",
        keywords=["Python", "API"]
    )


def test_analyze_job_saves_analysis(setup_client):
    client, db = setup_client

    with patch(
        "app.api.analysis.analyze_job_description",
        return_value=sample_analysis()
    ):
        response = client.post("/jobs/3/analyze")

    assert response.status_code == 200
    assert response.json()["role_title"] == "Python Developer"
    assert len(db.analyses) == 1


def test_analyze_job_updates_existing_analysis(setup_client):
    client, db = setup_client

    existing = JobAnalysis(
        id=10,
        job_id=3,
        role_title="Old Title",
        role_category="Old Category",
        required_skills=[],
        preferred_skills=[],
        responsibilities=[],
        keywords=[],
        model_name="old-model",
        analyzed_at=datetime.now(timezone.utc)
    )
    db.analyses.append(existing)

    with patch(
        "app.api.analysis.analyze_job_description",
        return_value=sample_analysis("Updated Python Developer")
    ):
        response = client.post("/jobs/3/analyze")

    assert response.status_code == 200
    assert response.json()["role_title"] == "Updated Python Developer"
    assert len(db.analyses) == 1


def test_get_saved_analysis(setup_client):
    client, db = setup_client

    with patch(
        "app.api.analysis.analyze_job_description",
        return_value=sample_analysis()
    ):
        client.post("/jobs/3/analyze")

    response = client.get("/jobs/3/analysis")

    assert response.status_code == 200
    assert response.json()["role_title"] == "Python Developer"


def test_get_analysis_not_found(setup_client):
    client, db = setup_client

    response = client.get("/jobs/999/analysis")

    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"


def test_analysis_not_found_for_existing_job(setup_client):
    client, db = setup_client

    response = client.get("/jobs/3/analysis")

    assert response.status_code == 404
    assert response.json()["detail"] == "Job analysis not found"


def test_gemini_failure_does_not_save_analysis(setup_client):
    client, db = setup_client

    with patch(
        "app.api.analysis.analyze_job_description",
        side_effect=GeminiAnalysisError("Temporary failure")
    ):
        response = client.post("/jobs/3/analyze")

    assert response.status_code == 502
    assert len(db.analyses) == 0
