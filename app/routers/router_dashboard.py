from fastapi import APIRouter, Depends, BackgroundTasks
from sqlmodel import Session
from app.database import get_session
from app.services.dashboard_services import get_dashboard, send_expiration_email

router = APIRouter()

@router.get("/{user_id}")
def dashboard_router(
    user_id: int,
    background_task: BackgroundTasks,
    session: Session = Depends(get_session)):

    dashboard = get_dashboard(session=session, user_id=user_id)
    background_task.add_task(send_expiration_email, session=session,  user_id= user_id)

    return dashboard
    