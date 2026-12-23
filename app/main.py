from fastapi import FastAPI
from app.core.config import settings
from app.api.v1 import tickets

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(tickets.router, prefix="/api/v1/tickets", tags=["tickets"])