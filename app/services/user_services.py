from sqlmodel import Session, select
from app.models.user import *
from app.core.security import*
from fastapi import HTTPException, status

def create_user(session: Session, user_data: UserCreate):

    user_db = User(
    username=user_data.username,
    email=user_data.email,
    password_hash=hash_password(user_data.password)
)
    
    session.add(user_db)
    session.commit()
    session.refresh(user_db)

    return user_db

def list_user(session: Session):
    
    statement = select(User)
    results = session.exec(statement)

    return results.all()

def login_user(session: Session, email: str, password: str):
    
    statement =  select(User).where(User.email == email)
    user = session.exec(statement).first()

    if not user:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Usuario não encontrado")
    else:
        if verify_password(password, user.password_hash) == True:

            token_access = create_access_token({"sub": str(user.user_id)})
            token_refresh = refresh_token({"sub": str(user.user_id)})
            return {"access_token": token_access, "token_type": "bearer", "refresh_token": token_refresh}
        
        else:
             
             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail="Email ou senha incorretos.")
        



