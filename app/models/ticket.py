
from datetime import datetime, timezone
from enum import Enum

from pydantic import BaseModel, EmailStr, Field, field_validator


class TicketPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class TicketStatus(str, Enum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

class BaseTicket(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    customer_email: EmailStr = Field(max_length=254)
    title: str = Field(min_length=5, max_length=150)
    description: str = Field(min_length=10, max_length=5000)
    priority: TicketPriority = TicketPriority.MEDIUM

    @field_validator("customer_name", mode="before")
    @classmethod
    def validate_customer_name(cls, value):
        if isinstance(value, str):
            value = value.strip()

        return value
    
    @field_validator("customer_email", mode="before")
    @classmethod
    def validate_customer_email(cls, value):
        if isinstance(value, str):
            value = value.strip()
        return value

    @field_validator("title", mode="before")
    @classmethod
    def validate_title(cls, value):
        if isinstance(value, str):
            value = value.strip()
        return value

    @field_validator("description", mode="before")
    @classmethod
    def validate_description(cls, value):
        if isinstance(value, str):
            value = value.strip()
        return value 


class Ticket(BaseTicket):
    ticket_id: str = Field(min_length=1, max_length=20)
    status: TicketStatus = TicketStatus.OPEN
    created_date: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

class CreateTicketRequest(BaseTicket):
    pass