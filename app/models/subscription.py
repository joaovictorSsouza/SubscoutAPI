from sqlmodel import SQLModel, Field
from datetime import date
from decimal import Decimal
from app.enumOptions import *
from pydantic import field_validator

# O que será comum em todas as classes
class SubscriptionBase(SQLModel):


    @field_validator('renewal_date')
    @classmethod
    def validar_renewal_date(cls, value):
        if value < date.today():
            raise ValueError("Data de renovação não pode estar no passado")
        return value
        
    name: str 
    price: Decimal = Field(max_digits=10, decimal_places=2, gt=0)
    currency: str = Field(max_length=3)
    renewal_date: date
    billing_cycle: BillingEnum
    status:StatusEnum = StatusEnum.ACTIVATE
    user_id: int

# O que será enviado ao db / 
class Subscription(SubscriptionBase, table=True):
    sub_id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.user_id")

# O que o usuario enviará para cadastro / 
class SubscriptionCreate(SubscriptionBase):
    pass

# O que o usuario ira receber / read
class SubscriptionRead(SubscriptionBase):
    sub_id: int

# O que o usuario irá atualizar
class SubscriptionUpdate(SubscriptionBase):
    name: str | None = None
    price: Decimal | None = None
    currency: str | None = None
    renewal_date: date | None = None
    billing_cycle: BillingEnum | None = None
    status: StatusEnum | None = None
    user_id: int | None = None
    



    
