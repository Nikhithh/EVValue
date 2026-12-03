from fastapi import FastAPI

app = FastAPI(
    title="EVValue ML Service",
    description="Machine Learning API for used EV price prediction",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to EVValue Machine Learning Service!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "EVValue ML Service"
    }