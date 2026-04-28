from fastapi import FastAPI, Depends
from app.core.config import settings
from app.routers import router_user, router_subscription, router_dashboard
from app.core.security import get_current_user

app = FastAPI(
    title="SubscoutAPI",
    debug=settings.DEBUG
)

app.include_router(
    router_user.router,
    prefix="/users",
    tags=["Users"]
)

app.include_router(
    router_subscription.router,
    prefix="/subscription",
    tags=["Subscription"],
    dependencies=[Depends(get_current_user)]
)

app.include_router(
    router_dashboard.router,
    prefix="/dashboard",
    tags=["dashboard"]
)



