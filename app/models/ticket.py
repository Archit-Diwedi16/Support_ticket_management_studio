from enum import StrEnum
from pydantic import BaseModel, Field, ValidationError
from datetime import datetime

class TicketPriority(StrEnum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class TicketStatus(StrEnum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

class Ticket(BaseModel):
    ticketId: str = Field(min_length=1, max_length=20)
    customerName: str = Field(min_length=1, max_length=20)
    customerEmail: str = Field(min_length=1, max_length=20)
    title: str = Field(min_length=1, max_length=20)
    description: str = Field(min_length=1, max_length=20)
    priority: TicketPriority = Field(default=TicketPriority.LOW)
    status: TicketStatus = Field(default=TicketStatus.OPEN)
    createdDate: datetime = Field(default_factory=datetime.now)