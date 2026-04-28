from app.models.subscription import *
from sqlmodel import Session
from fastapi import Depends, APIRouter, HTTPException, status
from app.database import get_session
from app.services.subscription_services import *
from typing import List

router = APIRouter()

#Rota para CREATE
@router.post("/create", response_model=SubscriptionRead)
def create_subscription_route(
        subscription_input: SubscriptionCreate,
        session: Session = Depends(get_session)):

    new_subcription = create_subscription(session=session, sub_data = subscription_input, user_id= subscription_input.user_id)

    return new_subcription
    
#Rota para READ
@router.get("/list/{user_id}", response_model=List[SubscriptionRead])   
def my_subscription_route(
        user_id: int,
        session: Session = Depends(get_session)):
    
    subscriptions = list_subscription(session=session, user_id=user_id)

    return subscriptions

#Rota para UPDATE
@router.patch("/update/{user_id}/{sub_id}", response_model=SubscriptionRead)
def update_subscription_route(user_id: int,
                              sub_id: int, 
                              update_input: SubscriptionUpdate,
                              session: Session = Depends(get_session)):
    
    update = update_subscription(session=session, sub_data= update_input, user_id= user_id, sub_id= sub_id,)

    if not update:
        raise HTTPException(status_code=404, detail="Assinatura não encontrada ou você não tem permissão.")

    return update

# Rota para DELETE
@router.delete("/delete/{user_id}/{sub_id}", response_model=SubscriptionRead)
def delete_subscription_route(
        user_id: int,
        sub_id: int,
        session: Session = Depends(get_session)
):
    
    delete = delete_subscription(session=session, user_id=user_id, sub_id=sub_id)

    if not delete:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Assinatura não encontrada ou você não tem permissão para excluí-la.")
    
    return delete
