from enum import StrEnum
from pydantic import BaseModel, Field, ValidationError, EmailStr
from datetime import datetime, timezone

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
    ticket_id: str = Field(min_length=1, max_length=20)
    customer_name: str = Field(min_length=1, max_length=100)
    customer_email: EmailStr = Field(min_length=1, max_length=100)
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=5000)
    priority: TicketPriority = Field(default=TicketPriority.MEDIUM)
    status: TicketStatus = Field(default=TicketStatus.OPEN)
    created_date: datetime = datetime.now(timezone.utc)