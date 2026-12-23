from pydantic import BaseModel, EmailStr, Field, field_validator
from app.models.ticket import TicketStatus, TicketPriority
from datetime import datetime, timezone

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
class TicketCreate(BaseTicket):
    pass

class TicketUpdate(BaseTicket):
    pass

class TicketResponse(BaseTicket):
    ticket_id: str = Field(min_length=1, max_length=20)
    status: TicketStatus = TicketStatus.OPEN
    created_date: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    upadated_date: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class TicketStatusUpdate(BaseModel):
    status: TicketStatus = TicketStatus.OPEN