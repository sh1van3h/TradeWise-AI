from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.user import User

from app.schemas.user import UserCreate

from app.utils.security import (
    hash_password,
    verify_password
)

from app.utils.jwt import create_access_token



def register_user(
    user: UserCreate,
    db: Session
):

    hashed_password = hash_password(
        user.password
    )


    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hashed_password,
        age=user.age,
        experience_level=user.experience_level
    )


    db.add(new_user)

    db.commit()

    db.refresh(new_user)


    return new_user





def login_user(
    form_data,
    db: Session
):

    db_user = db.query(User).filter(
        User.email == form_data.username
    ).first()


    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )


    password_correct = verify_password(
        form_data.password,
        db_user.password_hash
    )


    if not password_correct:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )


    access_token = create_access_token(
        data={
            "sub": str(db_user.id)
        }
    )


    return {
        "access_token": access_token,
        "token_type": "bearer"
    }