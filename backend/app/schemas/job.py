from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class JobCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    company: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1)

    location: str | None = Field(default=None, max_length=200)
    job_url: str | None = Field(default=None, max_length=2048)
    source: str = Field(default="manual", max_length=100)

class JobResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    company: str
    description: str
    location: str | None
    job_url: str | None
    source: str
    created_at: datetime
    updated_at: datetime