from fastapi import FastAPI

app = FastAPI(title="AI Job Search & Application Assistant")  # Creates the application instance


@app.get("/") # Registers a GET endpoint at the root URL /
def root():
    return {
        "message": "AI Job Search & Application Assistant API is running"
    } # Returns Python data that FastAPI converts into JSON.