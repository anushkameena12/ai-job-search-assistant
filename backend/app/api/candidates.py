
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.candidate import CandidateProfile
from app.schemas.candidate import (
    CandidateProfileCreate,
    CandidateProfileUpdate,
    CandidateProfileResponse
)

router = APIRouter(
    prefix="/candidates",
    tags=["Candidates"]
)


@router.post(
    "/",
    response_model=CandidateProfileResponse,
    status_code=201
)
def create_candidate(
    candidate_data: CandidateProfileCreate,
    db: Session = Depends(get_db)
):
    candidate = CandidateProfile(**candidate_data.model_dump())

    db.add(candidate)
    db.commit()
    db.refresh(candidate)

    return candidate


@router.get(
    "/{candidate_id}",
    response_model=CandidateProfileResponse
)
def get_candidate(
    candidate_id: int,
    db: Session = Depends(get_db)
):
    candidate = (
        db.query(CandidateProfile)
        .filter_by(id=candidate_id)
        .first()
    )

    if candidate is None:
        raise HTTPException(
            status_code=404,
            detail="Candidate profile not found"
        )

    return candidate


@router.put(
    "/{candidate_id}",
    response_model=CandidateProfileResponse
)
def update_candidate(
    candidate_id: int,
    candidate_data: CandidateProfileUpdate,
    db: Session = Depends(get_db)
):
    candidate = (
        db.query(CandidateProfile)
        .filter_by(id=candidate_id)
        .first()
    )

    if candidate is None:
        raise HTTPException(
            status_code=404,
            detail="Candidate profile not found"
        )

    updates = candidate_data.model_dump(exclude_unset=True)

    for field, value in updates.items():
        setattr(candidate, field, value)

    db.commit()
    db.refresh(candidate)

    return candidate
