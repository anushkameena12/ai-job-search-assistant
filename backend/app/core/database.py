from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from collections.abc import Generator
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from app.core.config import settings


if not settings.database_url:
    raise RuntimeError("DATABASE_URL is not configured")


database_url = make_url(settings.database_url).set(
    drivername="postgresql+psycopg"
)

engine = create_engine(
    database_url,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


class Base(DeclarativeBase):
    pass


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()