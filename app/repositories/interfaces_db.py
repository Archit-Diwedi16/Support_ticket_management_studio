from typing import Protocol

from app.models.ticket import Ticket, TicketStatus

class ITicketDBRepository(Protocol):
    async def create_ticket(self, ticket: Ticket) -> Ticket:
            ...
    
    async def get_ticket_by_id(self, ticket_id: str) -> Ticket | None:
        ...

    async def update_ticket(self, ticket_id: str, updated_ticket: Ticket) -> Ticket | None:
        ...

    async def delete_ticket(self, ticket_id: str) -> bool:
        ...

    async def get_all_tickets(self, **filters) -> list[Ticket]:
        ...

    async def update_ticket_status(self, ticket_id: str, status: TicketStatus) -> Ticket | None:
        ...