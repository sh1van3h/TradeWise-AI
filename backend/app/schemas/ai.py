from pydantic import BaseModel
from datetime import datetime


class RecommendationResponse(BaseModel):

    id: int

    recommendation: str

    created_at: datetime


    class Config:
        from_attributes = True