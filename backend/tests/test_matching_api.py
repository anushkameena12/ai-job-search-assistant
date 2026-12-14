from datetime import datetime, timezone
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.database import get_db
from app.models.candidate import CandidateProfile
from app.models.job import Job
from app.models.job_analysis import JobAnalysis


class FakeQuery:
    def __init__(self, data):
        self.data = data
        self.filters = []

    def filter(self, *conditions):
        self.filters.extend(conditions)
        return self

    def first(self):
        for item in self.data:
            matches = all(
                getattr(item, condition.left.key)
                == condition.right.value
                for condition in self.filters
            )
            if matches:
                return item
        return None


class FakeSession:
    def __init__(self):
        self.candidates = [
            CandidateProfile(
                id=2,
                full_name="Test Candidate",
                skills=[
                    "Python",
                    "FastAPI",
                    "PostgreSQL",
                    "JavaScript",
                ],
                experience_summary="B.Tech Data Science student",
                preferred_roles=["Python Developer"],
                preferred_locations=["Remote"],
            )
        ]

        self.jobs = [
            Job(
                id=3,
                title="Python Developer Intern",
                company="Example Tech",
                description="Python and FastAPI developer",
                location="Remote",
            )
        ]

        self.analyses = [
            JobAnalysis(
                id=1,
                job_id=3,
                role_title="Python Developer",
                role_category="Software Development",
                required_skills=["Python", "FastAPI"],
                preferred_skills=["PostgreSQL"],
                experience_requirement="0-1 years",
                responsibilities=["Build APIs"],
                employment_type="Full-time",
                work_arrangement="Remote",
                location="Remote",
                keywords=["Python", "API"],
                model_name="test-model",
                analyzed_at=datetime.now(timezone.utc),
            )
        ]

    def query(self, model):
        if model == CandidateProfile:
            return FakeQuery(self.candidates)

        if model == Job:
            return FakeQuery(self.jobs)

        if model == JobAnalysis:
            return FakeQuery(self.analyses)

        raise ValueError("Unexpected model")


@pytest.fixture
def setup_client():
    fake_db = FakeSession()

    def override_get_db():
        yield fake_db

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        yield client, fake_db

    app.dependency_overrides.clear()


def test_match_job_success(setup_client):
    client, db = setup_client

    response = client.post(
        "/jobs/3/match",
        params={"candidate_id": 2},
    )

    assert response.status_code == 200

    data = response.json()

    assert 0 <= data["match_score"] <= 100
    assert "Python" in data["matched_required_skills"]
    assert data["role_match"] is True
    assert data["location_match"] is True
    assert data["experience_evaluated"] is False
    assert "score_breakdown" in data


def test_match_job_candidate_not_found(setup_client):
    client, db = setup_client

    response = client.post(
        "/jobs/3/match",
        params={"candidate_id": 999},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Candidate profile not found"


def test_match_job_not_found(setup_client):
    client, db = setup_client

    response = client.post(
        "/jobs/999/match",
        params={"candidate_id": 2},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"


def test_match_job_analysis_not_found(setup_client):
    client, db = setup_client
    db.analyses.clear()

    response = client.post(
        "/jobs/3/match",
        params={"candidate_id": 2},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "Job analysis not found. Analyze the job first."
    )
