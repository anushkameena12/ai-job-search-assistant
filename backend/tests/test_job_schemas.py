import pytest
from pydantic import ValidationError
from datetime import datetime, timezone
from app.models import Job

from app.schemas.job import JobCreate, JobResponse


def test_job_create_valid_data():

    job = JobCreate(
        title="AI Automation Intern",
        company="Test Company",
        description="Python and workflow automation"
    )

    assert job.title == "AI Automation Intern"
    assert job.source == "manual"
    assert job.location is None


def test_job_create_rejects_empty_title():

    with pytest.raises(ValidationError):
        JobCreate(
            title="",
            company="Test Company",
            description="Testing validation"
        )


def test_job_response_from_orm_object():

    job = Job(
        id=1,
        title="AI Automation Intern",
        company="Test Company",
        description="Python and workflow automation",
        location="Remote India",
        job_url="https://example.com/jobs/1",
        source="manual",
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc)
    )

    response = JobResponse.model_validate(job)

    assert response.id == 1
    assert response.title == "AI Automation Intern"
    assert response.company == "Test Company"