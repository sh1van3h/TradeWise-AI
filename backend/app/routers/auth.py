from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.user import (
    UserCreate,
    UserResponse,
    UserLogin
)

from app.services import auth_service


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse
)
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    return auth_service.register_user(
        user,
        db
    )

@router.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    return auth_service.login_user(
        user,
        db
    )