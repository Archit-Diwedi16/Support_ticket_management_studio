from app.models.ticket import Ticket, TicketPriority, TicketStatus
from app.repositories.interfaces_db import ITicketDBRepository
from app.schemas.ticket import TicketCreate, TicketUpdate, TicketStatusUpdate
from app.core.exceptions import TicketNotFoundError


class TicketService:
    def __init__(self, ticket_repository: ITicketDBRepository):
        self.ticket_repository = ticket_repository

    async def create_ticket(self, create_ticket: TicketCreate) -> Ticket:
        ticket_data = create_ticket.model_dump()
        ticket_data.update(
            {
                "ticket_id": await self._generate_ticket_id(),
            }
        )
        ticket: Ticket = Ticket.model_validate(ticket_data)
        return await self.ticket_repository.create_ticket(ticket)

    async def get_ticket_by_id(self, ticket_id: str) -> Ticket:
        ticket = await self.ticket_repository.get_ticket_by_id(ticket_id)
        if ticket is None:
            raise TicketNotFoundError(f"ticket not found for {ticket_id}")
        return ticket

    async def get_all_tickets(self, **filters) -> list[Ticket]:
        tickets: list[Ticket] = await self.ticket_repository.get_all_tickets()
        for key, value in filters.items():
            if key == "status":
                value=value.tittle()
                if value not in TicketStatus.__members__:
                    raise ValueError(
                        f"Invalid status value: {value}. Valid values are: {[status.value for status in TicketStatus]}"
                    )
                tickets = [
                    ticket for ticket in tickets if ticket.status == TicketStatus(value)
                ]
            elif key == "priority":
                value=value.tittle()
                if value not in TicketPriority.__members__:
                    raise ValueError(
                        f"Invalid priority value: {value}. Valid values are: {[priority.value for priority in TicketPriority]}"
                    )
                tickets = [
                    ticket
                    for ticket in tickets
                    if ticket.priority == TicketPriority(value)
                ]
            elif key == "customer_email":
                tickets = [
                    ticket for ticket in tickets if ticket.customer_email == value
                ]
            elif key == "customer_name":
                tickets = [
                    ticket for ticket in tickets if ticket.customer_name == value
                ]
            elif key == "title":
                tickets = [ticket for ticket in tickets if ticket.title == value]
            elif key == "description":
                tickets = [ticket for ticket in tickets if ticket.description == value]
        return tickets

    async def delete_ticket(self, ticket_id: str) -> bool:
        deletion_status = await self.ticket_repository.delete_ticket(ticket_id)
        if deletion_status:
            return deletion_status
        raise TicketNotFoundError(f"ticket not found for {ticket_id}")

    async def update_ticket(self, ticket_id: str, updated_ticket: TicketUpdate) -> Ticket:
        ticket_data = updated_ticket.model_dump()
        original_ticket = await self.get_ticket_by_id(ticket_id)
        ticket_data.update(
            ticket_id=original_ticket.ticket_id,
            created_date=original_ticket.created_date,
        )
        ticket: Ticket = Ticket.model_validate(ticket_data)
        update_status = await self.ticket_repository.update_ticket(ticket_id, ticket)
        if update_status is None:
            raise TicketNotFoundError(f"ticket not found for {ticket_id}")
        return update_status

    async def update_ticket_status(self, ticket_id: str, status: TicketStatusUpdate) -> Ticket:
        await self.get_ticket_by_id(ticket_id)
        ticket_status:TicketStatus=status.status
        ticket_status_update = await self.ticket_repository.update_ticket_status(
            ticket_id, ticket_status
        )
        if ticket_status_update is None:
            raise TicketNotFoundError(f"ticket not found for {ticket_id}")
        return ticket_status_update

    async def _generate_ticket_id(self) -> str:
        tickets = await self.ticket_repository.get_all_tickets()
        if not tickets:
            return "TKT-" + str(1).zfill(4)
        max_ticket_id = max(int(ticket.ticket_id.split("-")[1]) for ticket in tickets)
        return "TKT-" + str(max_ticket_id + 1).zfill(4)
