from sqlmodel import SQLModel, Field
from pydantic import EmailStr


# O que será comum em todas as classes
class UserBase(SQLModel):

    username: str = Field(index=True, unique=True, max_length=20)
    email: EmailStr = Field(unique=True)

# O que será enviado ao db
class User(UserBase, table=True):

    user_id:int | None = Field(default=None, primary_key=True)
    password_hash: str = Field()

# O que o usuario enviará para cadastro
class UserCreate(UserBase):
    password: str = Field(min_length=8)

# O que o usuario ira receber
class UserRead(UserBase):
    user_id: int

#O que sera utilizado para login
class UserLogin(SQLModel):

    email: EmailStr
    password: str = Field(min_length=8)
    

class TokenRefresh(SQLModel):

    refresh_token: str