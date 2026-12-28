from fastapi import Depends, APIRouter
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.database.connection import get_db

router=APIRouter()

@router.get("/health")
async def health_check(
    db: AsyncSession =Depends(get_db)
):
    await db.execute(text("select 1"))
    return {
        "status":"Healthy",
        "database":"Connected"
    }