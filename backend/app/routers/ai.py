from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.dependencies.auth import get_current_user

from app.models.user import User

from app.schemas.ai import RecommendationResponse

from app.services.ai_service import (
    generate_recommendation,
    regenerate_recommendation,
    get_ai_history
)


router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)



@router.get(
    "/recommendation",
    response_model=RecommendationResponse
)
def recommendation(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return generate_recommendation(
        current_user.id,
        db
    )

@router.post(
    "/recommendation/regenerate",
    response_model=RecommendationResponse
)
def regenerate(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return regenerate_recommendation(
        current_user.id,
        db
    )

@router.get(
    "/history",
    response_model=list[RecommendationResponse]
)
def history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return get_ai_history(
        current_user.id,
        db
    )