from fastapi import Depends

from app.repositories.interfaces import ITicketRepository
from app.services.ticket_service import TicketService
from app.repositories.ticket_repository import TicketRepository
from app.services.interfaces import ITicketService


def get_ticket_repository() -> ITicketRepository:
    return TicketRepository()

def get_ticket_service(repository: ITicketRepository = Depends(get_ticket_repository)) -> ITicketService:
    return TicketService(repository)