from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.models.user import User
from app.dependencies.auth import get_current_user


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

from app.schemas.user import UserResponse


@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user