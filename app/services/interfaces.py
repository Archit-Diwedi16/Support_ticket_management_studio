from typing import Protocol

from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketUpdate, TicketStatusUpdate

class ITicketService(Protocol):
    def create_ticket(self, create_ticket: TicketCreate) -> Ticket:
        ...

    def get_ticket_by_id(self, ticket_id: str) -> Ticket:
        ...

    def get_all_tickets(self, **filters) -> list[Ticket]:
        ...

    def delete_ticket(self, ticket_id: str) -> bool:
        ...

    def update_ticket(self, ticket_id: str, updated_ticket: TicketUpdate) -> Ticket:
        ...

    def update_ticket_status(self, ticket_id: str, status: TicketStatusUpdate) -> Ticket:
        ...