from fastapi import Depends

from repositories.ticket_repository import TicketRepository
from services.ticket_service import TicketService


def get_ticket_repository() -> TicketRepository:
    return TicketRepository()

def get_ticket_service(repository: TicketRepository = Depends(get_ticket_repository)) -> TicketService:
    return TicketService(repository)