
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


class Ticket(BaseModel):
    ticket_id: str = Field(min_length=1, max_length=20)
    customer_name: str = Field(min_length=3, max_length=100)
    customer_email: EmailStr = Field(max_length=254)
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=5000)

    priority: TicketPriority = TicketPriority.MEDIUM
    status: TicketStatus = TicketStatus.OPEN

    created_date: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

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

    @field_validator("priority", mode="before")
    @classmethod
    def validate_priority(cls, value):
        if isinstance(value, TicketPriority):
            value = value.strip()
        return value

    @field_validator("status", mode="before")
    @classmethod
    def validate_status(cls, value):
        if isinstance(value, TicketStatus):
            value = value.strip()
        return value  