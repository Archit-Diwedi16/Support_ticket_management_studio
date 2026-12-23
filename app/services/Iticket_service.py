from typing import Protocol

class TicketService(Protocol):
    async def get_tickets(self):
        ...