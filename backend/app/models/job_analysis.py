
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    JSON,
    String,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class JobAnalysis(Base):

    __tablename__ = "job_analyses"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    job_id: Mapped[int] = mapped_column(
        ForeignKey("jobs.id", ondelete="CASCADE"),
        unique=True,
        nullable=False
    )

    role_title: Mapped[str] = mapped_column(
        String(200), nullable=False
    )

    role_category: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    required_skills: Mapped[list[str]] = mapped_column(
        JSON, nullable=False, default=list
    )

    preferred_skills: Mapped[list[str]] = mapped_column(
        JSON, nullable=False, default=list
    )

    experience_requirement: Mapped[str | None] = mapped_column(
        String(500), nullable=True
    )

    responsibilities: Mapped[list[str]] = mapped_column(
        JSON, nullable=False, default=list
    )

    employment_type: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    work_arrangement: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    location: Mapped[str | None] = mapped_column(
        String(200), nullable=True
    )

    keywords: Mapped[list[str]] = mapped_column(
        JSON, nullable=False, default=list
    )

    model_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    analyzed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
