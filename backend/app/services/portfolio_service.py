from sqlalchemy.orm import Session

from app.models.portfolio import PortfolioAsset
from app.schemas.portfolio import (
    PortfolioCreate,
    PortfolioUpdate
)

from fastapi import HTTPException



def create_portfolio_asset(
    data: PortfolioCreate,
    user_id: int,
    db: Session
):

    asset = PortfolioAsset(
        user_id=user_id,
        asset_name=data.asset_name,
        asset_type=data.asset_type,
        quantity=data.quantity,
        buy_price=data.buy_price,
        current_price=data.current_price,
        purchase_date=data.purchase_date
    )


    db.add(asset)

    db.commit()

    db.refresh(asset)


    return asset

def get_user_portfolio(
    user_id: int,
    db: Session
):

    return db.query(PortfolioAsset).filter(
        PortfolioAsset.user_id == user_id
    ).all()

def delete_portfolio_asset(
    asset_id: int,
    user_id: int,
    db: Session
):

    asset = db.query(PortfolioAsset).filter(
        PortfolioAsset.id == asset_id,
        PortfolioAsset.user_id == user_id
    ).first()


    if asset is None:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )


    db.delete(asset)

    db.commit()


    return {
        "message": "Asset deleted successfully"
    }

def update_portfolio_asset(
    asset_id: int,
    data: PortfolioUpdate,
    user_id: int,
    db: Session
):

    asset = db.query(PortfolioAsset).filter(
        PortfolioAsset.id == asset_id,
        PortfolioAsset.user_id == user_id
    ).first()

    if asset is None:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    asset.asset_name = data.asset_name
    asset.asset_type = data.asset_type
    asset.quantity = data.quantity
    asset.buy_price = data.buy_price
    asset.current_price = data.current_price
    asset.purchase_date = data.purchase_date

    db.commit()
    db.refresh(asset)

    return asset

def get_portfolio_summary(
    user_id: int,
    db: Session
):

    assets = db.query(PortfolioAsset).filter(
        PortfolioAsset.user_id == user_id
    ).all()


    total_assets = len(assets)

    total_investment = 0
    current_value = 0


    for asset in assets:

        investment = (
            asset.quantity *
            asset.buy_price
        )

        current = (
            asset.quantity *
            asset.current_price
        )

        total_investment += investment

        current_value += current


    profit_loss = (
        current_value -
        total_investment
    )


    if total_investment > 0:
        return_percentage = (
            profit_loss /
            total_investment
        ) * 100

    else:
        return_percentage = 0


    return {
        "total_assets": total_assets,
        "total_investment": round(total_investment, 2),
        "current_value": round(current_value, 2),
        "profit_loss": round(profit_loss, 2),
        "return_percentage": round(return_percentage, 2)
    }