
from pydantic import BaseModel, ConfigDict, Field


class CandidateProfileCreate(BaseModel):
    full_name: str = Field(min_length=1, max_length=100)
    skills: list[str] = Field(default_factory=list)
    experience_summary: str | None = None
    preferred_roles: list[str] = Field(default_factory=list)
    preferred_locations: list[str] = Field(default_factory=list)


class CandidateProfileUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=100)
    skills: list[str] | None = None
    experience_summary: str | None = None
    preferred_roles: list[str] | None = None
    preferred_locations: list[str] | None = None


class CandidateProfileResponse(CandidateProfileCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
