from fastapi import FastAPI

app = FastAPI(
    title="TradeWise AI",
    version="1.0.0",
    description="AI-powered investment advisor for personalized financial guidance."
)


@app.get("/")
def root():
    return {
        "message": "Welcome to TradeWise AI API"
    }