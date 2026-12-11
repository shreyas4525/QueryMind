from fastapi import FastAPI

app = FastAPI(
    title="QueryMind API",
    description="Autonomous Database Management Agent",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to QueryMind"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "QueryMind"
    }