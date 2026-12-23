from fastapi import Depends

from app.repositories.ticket_repository import TicketRepository
from app.services.ticket_service import TicketService


def get_ticket_repository() -> TicketRepository:
    return TicketRepository()

def get_ticket_service(repository: TicketRepository = Depends(get_ticket_repository)) -> TicketService:
    return TicketService(repository)