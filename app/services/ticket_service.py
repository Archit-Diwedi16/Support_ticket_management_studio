class TicketService:
    def __init__(self, ticket_repository):
        self.ticket_repository = ticket_repository

    def create_ticket(self, ticket):
        ticket.TicketId = self.generate_ticket_id()
        self.ticket_repository.create_ticket(ticket)

    def get_all_tickets(self):
        return self.ticket_repository.get_all_tickets()
    def generate_ticket_id(self):
        tickets = self.ticket_repository.get_all_tickets()
        if not tickets:
            return "TKT-"+str(1)
        max_ticket_id = max(ticket.TicketId for ticket in tickets)
        return "TKT-"+str(max_ticket_id + 1)