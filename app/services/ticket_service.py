from app.models.ticket import Ticket,TicketPriority, TicketStatus
from app.repositories.interfaces import ITicketRepository
from app.schemas.ticket import BaseTicket,TicketCreate


class TicketService:
    def __init__(self, ticket_repository:ITicketRepository):
        self.ticket_repository = ticket_repository

    def create_ticket(self, create_ticket: TicketCreate):
        ticket_data = create_ticket.model_dump()
        ticket_data.update({
            "ticket_id": self.generate_ticket_id(),
        })
        ticket: Ticket = Ticket.model_validate(ticket_data)
        self.ticket_repository.create_ticket(ticket)
        return ticket

    def get_all_tickets(self,**filters):
        tickets: list[Ticket] = self.ticket_repository.get_all_tickets()
        for key, value in filters.items():
            if key == "status":
                if(value not in TicketStatus.__members__):
                    raise ValueError(f"Invalid status value: {value}. Valid values are: {[status.value for status in TicketStatus]}")
                tickets = [ticket for ticket in tickets if ticket.status == TicketStatus(value)]
            elif key == "priority":
                if(value not in TicketPriority.__members__):
                    raise ValueError(f"Invalid priority value: {value}. Valid values are: {[priority.value for priority in TicketPriority]}")
                tickets = [ticket for ticket in tickets if ticket.priority == TicketPriority(value)]
            elif key == "customer_email":
                tickets = [ticket for ticket in tickets if ticket.customer_email == value]
            elif key == "customer_name":
                tickets = [ticket for ticket in tickets if ticket.customer_name == value]
            elif key == "title":
                tickets = [ticket for ticket in tickets if ticket.title == value]
            elif key == "description":
                tickets = [ticket for ticket in tickets if ticket.description == value]
        return tickets

    def generate_ticket_id(self):
        tickets = self.ticket_repository.get_all_tickets()
        if not tickets:
            return "TKT-"+str(1).zfill(4)
        max_ticket_id = max(int(ticket.ticket_id.split("-")[1]) for ticket in tickets)
        return "TKT-"+str(max_ticket_id + 1).zfill(4)