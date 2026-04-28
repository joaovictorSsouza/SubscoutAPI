from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.models.user import *
from app.database import get_session
from app.services.user_services import *
from typing import List
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import create_access_token

router = APIRouter()



#rota de create
@router.post("/register", response_model=UserRead)
def user_create_router(
    user_input: UserCreate,
    session: Session = Depends(get_session)):

    new_user = create_user(session=session, user_data=user_input)

    return new_user
    
#rota de read
@router.get("/list", response_model=List[UserRead])
def user_read_router(session:Session = Depends(get_session)):

    users = list_user(session=session)

    return users 

#rota para login
@router.post("/login", response_model=dict)
def login_user_router(from_data: OAuth2PasswordRequestForm = Depends(), session:Session = Depends(get_session)):

    user= login_user(session=session, email= from_data.username, password= from_data.password)

    return user


@router.post("/refresh", response_model=dict)
def login_refresh_router(token_data: TokenRefresh, session: Session = Depends(get_session)):

    user_refresh = verify_refresh(token_data.refresh_token)
    token = create_access_token({"sub": user_refresh["sub"]})

    return {"access_token": token, "token_type": "bearer"}




    
