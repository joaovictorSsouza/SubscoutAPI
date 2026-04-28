from sqlmodel import Session, select
from app.models.subscription import *



def create_subscription(session: Session, sub_data: SubscriptionCreate, user_id: int):
    
    # 1. Transformamos o Schema (Pydantic/SQLModel) em um objeto de Tabela
    db_sub = Subscription.model_validate(sub_data)

    # 2. Garantimos que o user_id seja o que passamos como argumento
    db_sub.user_id = user_id

    # 3. Adicionamos ao "estágio" (stage) da sessão
    session.add(db_sub)

    # 4. Confirmamos a transação no banco de dados
    session.commit()

    # 5. Atualizamos o objeto db_sub para pegar o ID gerado pelo banco
    session.refresh(db_sub)

    return db_sub

def list_subscription(session: Session, user_id: int):
    
    statement = select(Subscription).where(Subscription.user_id == user_id)

    results = session.exec(statement)

    return results.all()

def update_subscription(session: Session, sub_data: SubscriptionUpdate, user_id: int, sub_id: int):
    
    db_sub = session.get(Subscription, sub_id)

    if not db_sub or db_sub.user_id != user_id:
        return None
    
    update_dict = sub_data.model_dump(exclude_unset=True)
    db_sub.sqlmodel_update(update_dict)

    session.add(db_sub)
    session.commit()
    session.refresh(db_sub)

    return db_sub

def delete_subscription(session: Session, user_id: int, sub_id: int):
    
    db_sub = session.get(Subscription, sub_id)

    if not db_sub or db_sub.user_id != user_id:
        return False
    
    session.delete(db_sub)
    session.commit()

    return True

    







