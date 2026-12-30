from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.repositories.interfaces import ITicketRepository
from app.repositories.interfaces_db import ITicketDBRepository
from app.repositories.ticket_db_repository import TicketDBRepository
from app.services.interfaces_db import ITicketDBService
from app.services.ticket_service import TicketService
from app.repositories.ticket_repository import TicketRepository
from app.services.interfaces import ITicketService
from app.services.ticket_service_db import TicketDBService


def get_ticket_repository() -> ITicketRepository:
    return TicketRepository()

def get_ticket_service(repository: ITicketRepository = Depends(get_ticket_repository)) -> ITicketService:
    return TicketService(repository)

def get_ticket_db_repository(db:AsyncSession = Depends(get_db)) -> ITicketDBRepository:
    return TicketDBRepository(db)

def get_ticket_db_service(repository:ITicketDBRepository = Depends(get_ticket_db_repository)) -> ITicketDBService:
    return TicketDBService(repository)