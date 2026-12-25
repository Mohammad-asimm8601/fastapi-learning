from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from sqlalchemy.exc import IntegrityError
from pydantic import BaseModel, Field, EmailStr
from database.database import get_db
from security import hash_password, verify_password, create_access_token
import models
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from security import verify_access_token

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
        select(models.User).where(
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

    hashed_pass = hash_password(data.password)

    new_user = models.User(
        username = data.username,
        email = data.email,
        hashed_password = hashed_pass
    )
    try:
        db.add(new_user)
        db.commit()
    except IntegrityError as e:
        db.rollback()

        if getattr(e.orig, "sqlstate", None) == "23505":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username or email already registered"
            ) from e

        raise

    db.refresh(new_user)
    return new_user


class UserLogin(BaseModel):
    email: EmailStr
    password:str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK
)
def login_user(
    data: UserLogin,
    db: Session = Depends(get_db)
):
    user = db.scalar(
        select(models.User).where(
            models.User.email == data.email
        )
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid email or password"
        )

    verify_pass = verify_password(data.password, user.hashed_password)

    if not verify_pass or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid email or password"
        )

    access_token = create_access_token(user.user_id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

bearer_scheme = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    user_id = verify_access_token(token)

    user = db.get(models.User, user_id)

    if user is None or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user


@router.get(
    "/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def get_profile(
    current_user: models.User = Depends(get_current_user)
):
    return current_user

    

