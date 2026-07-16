from fastapi import FastAPI
from app.core.config import settings


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="AI-powered investment advisor for personalized financial guidance."
)


@app.get("/")
def root():
    return {
        "message": "Welcome to TradeWise AI API"
    }