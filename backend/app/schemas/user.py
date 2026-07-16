from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    age: int | None = None
    experience_level: str | None = None


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    age: int | None
    experience_level: str | None

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str