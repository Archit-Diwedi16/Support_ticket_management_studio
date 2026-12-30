from typing import Protocol

from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketUpdate, TicketStatusUpdate

class ITicketDBService(Protocol):
    async def create_ticket(self, create_ticket: TicketCreate) -> Ticket:
        ...

    async def get_ticket_by_id(self, ticket_id: str) -> Ticket:
        ...

    async def get_all_tickets(self, **filters) -> list[Ticket]:
        ...

    async def delete_ticket(self, ticket_id: str) -> bool:
        ...

    async def update_ticket(self, ticket_id: str, updated_ticket: TicketUpdate) -> Ticket:
        ...

    async def update_ticket_status(self, ticket_id: str, status: TicketStatusUpdate) -> Ticket:
        ...