from app.models.ticket import CreateTicketRequest, Ticket, TicketStatus
class TicketService:
    def __init__(self, ticket_repository):
        self.ticket_repository = ticket_repository

    def create_ticket(self, create_ticket: CreateTicketRequest):
        ticket_data = create_ticket.model_dump()
        ticket_data.update({
            "ticket_id": self.generate_ticket_id(),
        })
        ticket: Ticket = Ticket.model_validate(ticket_data)
        self.ticket_repository.create_ticket(ticket)
        return ticket

    def get_all_tickets(self):
        return self.ticket_repository.get_all_tickets()
    def generate_ticket_id(self):
        tickets = self.ticket_repository.get_all_tickets()
        if not tickets:
            return "TKT-"+str(1).zfill(4)
        max_ticket_id = max(int(ticket.ticket_id.split("-")[1]) for ticket in tickets)
        return "TKT-"+str(max_ticket_id + 1).zfill(4)