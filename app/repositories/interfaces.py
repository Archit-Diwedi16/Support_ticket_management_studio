from typing import Protocol
from app.models.ticket import Ticket

class ITicketRepository(Protocol):
    def create_ticket(self, ticket: Ticket) -> Ticket:
        ...

    def get_ticket_by_id(self, ticket_id: str) -> Ticket | None:
        ...

    def update_ticket(self, ticket_id: str, ticket: Ticket) -> Ticket | None:
        ...

    def delete_ticket(self, ticket_id: str) -> bool:
        ...

    def list_tickets(self) -> list[Ticket]:
        ...

    def update_ticket_status(self, ticket_id: str, status: str) -> Ticket | None:
        ...