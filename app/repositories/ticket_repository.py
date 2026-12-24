from pathlib import Path
from datetime import datetime, timezone

from pydantic import TypeAdapter
from app.models.ticket import Ticket, TicketStatus


class TicketRepository:
    __file_path: Path = Path(__file__).resolve().parent.parent / "data" / "ticket.json"

    def _ensure_file_exists(self):
        if not self.__file_path.exists():
            self.__file_path.parent.mkdir(parents=True, exist_ok=True)
            self.__file_path.write_text("[]", encoding="utf-8")

    def create_ticket(self, ticket: Ticket) -> Ticket:
        self._ensure_file_exists()
        tickets = self._read_tickets_from_file()
        tickets.append(ticket)
        self._write_tickets_to_file(tickets)
        return ticket

    def get_all_tickets(self) -> list[Ticket]:
        return self._read_tickets_from_file()

    def get_ticket_by_id(self, ticket_id: str) -> Ticket | None:
        tickets = self._read_tickets_from_file()
        for ticket in tickets:
            if ticket.ticket_id == ticket_id:
                return ticket
        return None

    def _read_tickets_from_file(self):
        self._ensure_file_exists()
        json_text: str = self.__file_path.read_text(encoding="utf-8")
        ticket_adapter = TypeAdapter(list[Ticket])
        tickets = ticket_adapter.validate_json(json_text)
        return tickets

    def _write_tickets_to_file(self, tickets: list[Ticket]):
        updated_tickets = TypeAdapter(list[Ticket]).dump_json(tickets).decode("utf-8")
        self.__file_path.write_text(updated_tickets, encoding="utf-8")

    def delete_ticket(self, ticket_id: str) -> bool:
        tickets = self._read_tickets_from_file()
        updated_tickets = [
            ticket for ticket in tickets if ticket.ticket_id != ticket_id
        ]
        if len(updated_tickets) == len(tickets):
            return False
        self._write_tickets_to_file(updated_tickets)
        return True

    def update_ticket(self, ticket_id: str, updated_ticket: Ticket) -> Ticket | None:
        tickets = self._read_tickets_from_file()
        for index, ticket in enumerate(tickets):
            if ticket.ticket_id == ticket_id:
                original_ticket = tickets[index]
                tickets[index] = updated_ticket
                tickets[index].updated_date = datetime.now(timezone.utc)
                tickets[index].created_date = original_ticket.created_date
                tickets[index].ticket_id = original_ticket.ticket_id
                self._write_tickets_to_file(tickets)
                return tickets[index]
        return None

    def update_ticket_status(
        self, ticket_id: str, status: TicketStatus
    ) -> Ticket | None:
        tickets = self._read_tickets_from_file()
        for index, ticket in enumerate(tickets):
            if ticket.ticket_id == ticket_id:
                tickets[index].status = status
                tickets[index].updated_date = datetime.now(timezone.utc)
                self._write_tickets_to_file(tickets)
                return tickets[index]
        return None
