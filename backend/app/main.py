from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

@app.get("/") # Registers a GET endpoint at the root URL /
def root():
    return {
        "message": "AI Job Search & Application Assistant API is running"
    } # Returns Python data that FastAPI converts into JSON.

@app.get("/health")

def health_check():
    return {
        "status": "healthy",
        "environment": settings.environment
    } # Returns a JSON response indicating the health status of the application.