from passlib.context import CryptContext
from app.models.user import*
from jose import jwt, JWTError
from app.core.config import settings
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException,status
from sqlmodel import select, Session
from app.database import get_session

pwd_context = CryptContext(schemes=["bcrypt"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

def hash_password(password: str):
    
    password_hash = pwd_context.hash(password)
    return password_hash
def verify_password(password: str, hashed_password: str):
    
    password_verify = pwd_context.verify(password, hashed_password)
    return password_verify

def create_access_token(data: dict):
    
    data["type"] = "access"
    data["exp"] = datetime.utcnow() + timedelta(minutes=30)
    token = jwt.encode(data, settings.SECRET_KEY, algorithm="HS256")
    return token

def refresh_token(data: dict):

    data["type"] = "refresh"
    data["exp"] = datetime.utcnow() + timedelta(days=7)
    token = jwt.encode(data, settings.SECRET_KEY, algorithm="HS256")
    return token

def verify_refresh(token: str):

    try:

        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])

    except:
        raise HTTPException(status_code=401, detail="Token Invalido")
    
    if payload["type"] != "refresh":
        raise HTTPException(status_code=401, detail="Token Invalido")
    return payload

def get_current_user(session: Session = Depends(get_session), token: str = Depends(oauth2_scheme)):
    
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
       

    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido")
    
    statement = select(User).where(User.user_id == int(payload["sub"]))
    user_validator = session.exec(statement).first()

    if user_validator == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario não encontrado")
        
    return user_validator
