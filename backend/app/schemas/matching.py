
from pydantic import BaseModel, Field


class MatchBreakdown(BaseModel):
    required_skills: float
    preferred_skills: float
    role_alignment: int
    location_alignment: int


class JobMatchResponse(BaseModel):
    match_score: int = Field(ge=0, le=100)
    matched_required_skills: list[str]
    missing_required_skills: list[str]
    matched_preferred_skills: list[str]
    role_match: bool
    location_match: bool
    experience_requirement: str | None
    experience_evaluated: bool
    score_breakdown: MatchBreakdown
