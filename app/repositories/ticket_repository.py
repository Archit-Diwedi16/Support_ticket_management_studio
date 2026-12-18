from pathlib import Path

from pydantic import BaseModel,TypeAdapter
from app.models.ticket import Ticket

class TicketRepository:
    file_path: Path = Path("app/data/ticket.json")

    def create_ticket(self, ticket):
        tickets=self.get_all_tickets()
        tickets.append(ticket)
        updated_tickets = TypeAdapter(list[Ticket]).dump_json(tickets).decode("utf-8")
        self.file_path.write_text(updated_tickets, encoding="utf-8")

    def get_all_tickets(self):
        json_text: str = self.file_path.read_text(encoding="utf-8")
        ticket_adapter = TypeAdapter(list[Ticket])
        tickets = ticket_adapter.validate_json(json_text)
        return tickets