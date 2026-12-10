
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.models.job import Job
from app.models.job_analysis import JobAnalysis
from app.schemas.job_analysis import JobAnalysisResponse
from app.integrations.gemini import (
    analyze_job_description,
    GeminiNotConfiguredError,
    GeminiAnalysisError
)


router = APIRouter(
    prefix="/jobs",
    tags=["Job Analysis"]
)


@router.get(
    "/{job_id}/analysis",
    response_model=JobAnalysisResponse
)
def get_job_analysis(
    job_id: int,
    db: Session = Depends(get_db)
):
    job = db.query(Job).filter_by(id=job_id).first()

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    analysis = (
        db.query(JobAnalysis)
        .filter_by(job_id=job_id)
        .first()
    )

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Job analysis not found"
        )

    return analysis



@router.post(
    "/{job_id}/analyze",
    response_model=JobAnalysisResponse
)
def analyze_job(
    job_id: int,
    db: Session = Depends(get_db)
):

    job = db.query(Job).filter_by(id=job_id).first()

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    try:
        analysis_data = analyze_job_description(
            job.description
        )

    except GeminiNotConfiguredError:
        raise HTTPException(
            status_code=503,
            detail="Gemini API is not configured"
        )

    except GeminiAnalysisError:
        raise HTTPException(
            status_code=502,
            detail="Job analysis service failed"
        )

    analysis = (
        db.query(JobAnalysis)
        .filter_by(job_id=job_id)
        .first()
    )

    if analysis is None:

        analysis = JobAnalysis(
            job_id=job_id,
            **analysis_data.model_dump(),
            model_name=settings.gemini_model
        )

        db.add(analysis)

    else:

        for field, value in analysis_data.model_dump().items():
            setattr(analysis, field, value)

        analysis.model_name = settings.gemini_model

    db.commit()
    db.refresh(analysis)

    return analysis
