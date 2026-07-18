from pydantic import BaseModel
from datetime import datetime


class PortfolioCreate(BaseModel):

    asset_name: str

    asset_type: str

    quantity: float

    buy_price: float

    current_price: float

    purchase_date: datetime | None = None



class PortfolioResponse(BaseModel):

    id: int

    asset_name: str

    asset_type: str

    quantity: float

    buy_price: float

    current_price: float

    purchase_date: datetime | None

    created_at: datetime


    class Config:
        from_attributes = True

class PortfolioUpdate(BaseModel):
    asset_name: str

    asset_type: str

    quantity: float

    buy_price: float

    current_price: float

    purchase_date: datetime

from pydantic import BaseModel


class PortfolioSummaryResponse(BaseModel):

    total_assets: int

    total_investment: float

    current_value: float

    profit_loss: float

    return_percentage: float