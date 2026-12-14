
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.job import Job
from app.schemas.job import JobCreate, JobResponse

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)


def normalize_value(value: str | None) -> str:
    """Normalize text for duplicate comparison."""
    return " ".join((value or "").lower().split())


@router.post("/", response_model=JobResponse, status_code=201)
def create_job(
    job_data: JobCreate,
    db: Session = Depends(get_db)
):
    normalized_title = normalize_value(job_data.title)
    normalized_company = normalize_value(job_data.company)
    normalized_location = normalize_value(job_data.location)

    existing_jobs = db.query(Job).all()

    for existing_job in existing_jobs:
        is_duplicate = (
            normalize_value(existing_job.title) == normalized_title
            and normalize_value(existing_job.company) == normalized_company
            and normalize_value(existing_job.location) == normalized_location
        )

        if is_duplicate:
            raise HTTPException(
                status_code=409,
                detail="This job already exists."
            )

    new_job = Job(**job_data.model_dump())

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job


@router.get("/", response_model=list[JobResponse])
def get_jobs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db)
):
    jobs = (
        db.query(Job)
        .order_by(Job.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return jobs


@router.get("/{job_id}", response_model=JobResponse)
def get_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    job = db.query(Job).filter_by(id=job_id).first()

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job
