from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timezone


from app.models.ticket import Ticket, TicketStatus
from app.models.tickets_db import TicketDB


class TicketDBRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_ticket(self, ticket: Ticket) -> Ticket:
        ticket_db = TicketDB(**ticket.model_dump())

        self.db.add(ticket_db)

        await self.db.commit()

        await self.db.refresh(ticket_db)

        return Ticket.model_validate(ticket_db, from_attributes=True)

    async def get_ticket_by_id(self, ticket_id: str) -> Ticket | None:

        statement = select(TicketDB).where(TicketDB.ticket_id == ticket_id)

        result = await self.db.execute(statement)

        ticket_db = result.scalar_one_or_none()
        if ticket_db is None:
            return None
        return Ticket.model_validate(ticket_db, from_attributes=True)

    async def get_all_tickets(self, **filters) -> list[Ticket]:

        statement = select(TicketDB).filter_by(**filters)

        result = await self.db.execute(statement)

        tickets_db = result.scalars().all()

        return [
            Ticket.model_validate(ticket, from_attributes=True) for ticket in tickets_db
        ]

    async def update_ticket(
        self, ticket_id: str, updated_ticket: Ticket
    ) -> Ticket | None:

        statement = select(TicketDB).where(TicketDB.ticket_id == ticket_id)

        result = await self.db.execute(statement)

        ticket_db = result.scalar_one_or_none()

        if ticket_db is None:
            return None

        ticket_data = updated_ticket.model_dump()

        for field, value in ticket_data.items():
            if field != "ticket_id":
                setattr(ticket_db, field, value)

        ticket_db.updated_date = datetime.now(timezone.utc)

        await self.db.commit()

        await self.db.refresh(ticket_db)

        return Ticket.model_validate(ticket_db, from_attributes=True)

    async def delete_ticket(self, ticket_id: str) -> bool:

        statement = select(TicketDB).where(TicketDB.ticket_id == ticket_id)

        result = await self.db.execute(statement)

        ticket_db = result.scalar_one_or_none()

        if ticket_db is None:
            return False

        await self.db.delete(ticket_db)

        await self.db.commit()

        return True

    async def update_ticket_status(
        self, ticket_id: str, status: TicketStatus
    ) -> Ticket | None:

        statement = select(TicketDB).where(TicketDB.ticket_id == ticket_id)

        result = await self.db.execute(statement)

        ticket_db = result.scalar_one_or_none()

        if ticket_db is None:
            return None

        ticket_db.status = status.value

        ticket_db.updated_date = datetime.now(timezone.utc)

        await self.db.commit()

        await self.db.refresh(ticket_db)

        return Ticket.model_validate(ticket_db, from_attributes=True)
