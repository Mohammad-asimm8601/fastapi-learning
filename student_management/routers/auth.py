from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import Select, or_
from pydantic import BaseModel, Field, EmailStr
from database.database import get_db
from security import hash_password
import models

router = APIRouter(
    prefix = "/auth",
    tags= ["Authentication"]
)

class UserRegister(BaseModel):
    username: str = Field(min_length=3)
    email: EmailStr
    password: str = Field(min_length=8)

class UserResponse(BaseModel):
    user_id: int
    username:str
    email:EmailStr
    is_active: bool



@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)

def user_register(
    data:UserRegister,
    db: Session = Depends(get_db)
):
    existing_user = db.scalar(
        Select(models.user).where(
            or_(
                models.User.email == data.email,
                models.User.username == data.username
            )
        )
    )
    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail= "Username or email already registered"
        )

