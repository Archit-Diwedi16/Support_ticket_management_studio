from pathlib import Path

from pydantic import BaseModel,TypeAdapter
from app.models.ticket import Ticket

class TicketRepository(BaseModel):
    tickets: list[Ticket] = []
    file_path: Path = Path("app/data/tickets.json")
    json_text: str = file_path.read_text(encoding="utf-8")

    def create_ticket(self, ticket):
        self.get_all_tickets()
        self.tickets.append(ticket)
        updated_tickets = TypeAdapter(list[Ticket]).dump_json(self.tickets).decode("utf-8")
        self.file_path.write_text(updated_tickets, encoding="utf-8")

    def get_all_tickets(self):
        json_text: str = self.file_path.read_text(encoding="utf-8")
        ticket_adapter = TypeAdapter(list[Ticket])
        self.tickets = ticket_adapter.validate_json(json_text)
        return self.tickets