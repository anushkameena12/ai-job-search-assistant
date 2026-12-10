
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.candidate import CandidateProfile
from app.models.job import Job
from app.models.job_analysis import JobAnalysis
from app.schemas.matching import JobMatchResponse
from app.services.matching import calculate_match

router = APIRouter(prefix="/jobs", tags=["Matching"])


@router.post("/{job_id}/match", response_model=JobMatchResponse)
def match_job(
    job_id: int,
    candidate_id: int,
    db: Session = Depends(get_db),
):
    candidate = db.query(CandidateProfile).filter(
        CandidateProfile.id == candidate_id
    ).first()

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate profile not found",
        )

    job = db.query(Job).filter(Job.id == job_id).first()

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found",
        )

    analysis = db.query(JobAnalysis).filter(
        JobAnalysis.job_id == job_id
    ).first()

    if not analysis:
        raise HTTPException(
            status_code=404,
            detail="Job analysis not found. Analyze the job first.",
        )

    result = calculate_match(
        candidate,
        analysis,
        job_location=job.location,
    )

    return result
