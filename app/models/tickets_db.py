from datetime import datetime, timezone

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.models.ticket import TicketPriority, TicketStatus

class TicketDB(Base):
    __tablename__="tickets"

    ticket_id:Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    customer_name:Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    customer_email: Mapped[str] = mapped_column(
        String(254),
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    priority: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=TicketPriority.MEDIUM.value
    )
    status: Mapped[str] = mapped_column(
        String(20),
        default=TicketStatus.OPEN.value,
        nullable=False
    )
    created_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )
    updated_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None
    )