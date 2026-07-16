from fastapi import FastAPI

from app.core.config import settings
from app.routers import auth


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="AI-powered investment advisor"
)


app.include_router(auth.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to TradeWise AI API"
    }