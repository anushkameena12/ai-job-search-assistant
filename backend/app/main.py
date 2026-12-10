from fastapi import FastAPI
from app.core.config import settings
from app.api.jobs import router as jobs_router
from app.api.analysis import router as analysis_router
from app.api.candidates import router as candidates_router
from app.api.matching import router as matching_router



app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

app.include_router(jobs_router)
app.include_router(analysis_router)
app.include_router(candidates_router)
app.include_router(matching_router)


@app.get("/")
def root():
    return {
        "message": "AI Job Search & Application Assistant API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "environment": settings.environment
    }