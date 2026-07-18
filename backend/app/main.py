from fastapi import FastAPI

from app.core.config import settings
from app.routers import auth
from app.routers import users
from app.routers import risk_assessment
from app.routers import portfolio
from app.routers import ai


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="AI-powered investment advisor"
)


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(risk_assessment.router)
app.include_router(portfolio.router)
app.include_router(ai.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to TradeWise AI API"
    }