import os 

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine
)

load_dotenv()

DATABASE_URL =os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not configured")

# 1. create Database engine
engine : AsyncEngine= create_async_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)

# 2. Create session factory
AsyncSessionLocal :async_sessionmaker[AsyncSession]= async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)

# 3. Database session dependency 
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session