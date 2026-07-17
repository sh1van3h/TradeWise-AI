from pydantic import BaseModel
from typing import Literal
from datetime import datetime


class RiskAssessmentRequest(BaseModel):

    age: int

    investing_experience: Literal[
        "0",
        "1-3",
        "3-7",
        "7+"
    ]

    loss_tolerance: Literal[
        "sell_everything",
        "sell_some",
        "hold",
        "buy_more"
    ]

    investment_horizon: Literal[
        "<1",
        "1-3",
        "3-5",
        "5+"
    ]

    investment_goal: Literal[
        "capital_preservation",
        "regular_income",
        "balanced_growth",
        "maximum_growth"
    ]

    investment_percentage: Literal[
        "<10",
        "10-25",
        "25-40",
        "40+"
    ]

    trading_experience: Literal[
        "none",
        "mutual_funds",
        "stocks",
        "futures"
    ]


class RiskAssessmentResponse(BaseModel):

    id: int
    risk_score: int
    risk_level: str
    created_at: datetime


    class Config:
        from_attributes = True