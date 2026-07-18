from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.dependencies.auth import get_current_user

from app.models.user import User

from app.schemas.portfolio import (
    PortfolioCreate,
    PortfolioResponse,
    PortfolioUpdate,
    PortfolioSummaryResponse
)

from app.services.portfolio_service import (
    create_portfolio_asset,
    get_user_portfolio,
    delete_portfolio_asset,
    update_portfolio_asset,
    get_portfolio_summary
)

router = APIRouter(
    prefix="/portfolio",
    tags=["Portfolio"]
)


@router.post(
    "",
    response_model=PortfolioResponse
)
def add_asset(
    asset: PortfolioCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return create_portfolio_asset(
        asset,
        current_user.id,
        db
    )

@router.get(
    "",
    response_model=list[PortfolioResponse]
)
def get_portfolio(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return get_user_portfolio(
        current_user.id,
        db
    )

@router.get(
    "/summary",
    response_model=PortfolioSummaryResponse
)
def portfolio_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return get_portfolio_summary(
        current_user.id,
        db
    )

@router.delete("/{asset_id}")
def remove_asset(
    asset_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return delete_portfolio_asset(
        asset_id,
        current_user.id,
        db
    )

@router.put(
    "/{asset_id}",
    response_model=PortfolioResponse
)
def update_asset(
    asset_id: int,
    asset: PortfolioUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return update_portfolio_asset(
        asset_id,
        asset,
        current_user.id,
        db
    )

