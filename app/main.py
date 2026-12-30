from fastapi import FastAPI, Request
from starlette.responses import JSONResponse
from app.core.config import settings
from app.api.v1 import tickets,health
from app.api.v2 import tickets as tickets_db
from app.core.exceptions import AppException

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)


@app.exception_handler(AppException)
async def handle_app_exception(
    request: Request,
    exc: AppException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.message,
            "path": request.url.path
        }
    )

app.include_router(tickets.router, prefix="/api/v1/tickets", tags=["tickets"])
app.include_router(tickets_db.router,prefix="/api/v2/tickets",tags=["tickets"])
app.include_router(health.router,tags=["health"])