
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class JobAnalysisData(BaseModel):

    role_title: str
    role_category: str

    required_skills: list[str] = Field(default_factory=list)
    preferred_skills: list[str] = Field(default_factory=list)

    experience_requirement: str | None = None

    responsibilities: list[str] = Field(default_factory=list)

    employment_type: str | None = None
    work_arrangement: str | None = None
    location: str | None = None

    keywords: list[str] = Field(default_factory=list)


class JobAnalysisResponse(JobAnalysisData):

    model_config = ConfigDict(from_attributes=True)

    id: int
    job_id: int
    model_name: str
    analyzed_at: datetime
