from pydantic import Field
from app.models.ticket import TicketStatus, BaseTicket
from datetime import datetime, timezone


class TicketCreate(BaseTicket):
    pass

class TicketUpdate(BaseTicket):
    pass

class TicketResponse(BaseTicket):
    ticket_id: str = Field(min_length=1, max_length=20)
    status: TicketStatus = TicketStatus.OPEN
    created_date: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class TicketStatusUpdate():
    ticket_id: str = Field(min_length=1, max_length=20)
    status: TicketStatus = TicketStatus.OPEN