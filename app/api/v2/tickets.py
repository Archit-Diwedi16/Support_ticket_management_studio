from fastapi import APIRouter, Depends, Path
from app.dependencies import get_ticket_db_service
from app.schemas.ticket import TicketResponse, TicketCreate, TicketUpdate, TicketStatusUpdate
from app.services.interfaces_db import ITicketDBService

router = APIRouter()


@router.get("", response_model=list[TicketResponse])
async def get_all_tickets(service: ITicketDBService = Depends(get_ticket_db_service)):
    return await service.get_all_tickets()


@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket_by_id(
    ticket_id: str = Path(
        ..., description="Unique Id of Ticket", min_length=8, max_length=20
    ),
    service: ITicketDBService = Depends(get_ticket_db_service),
):
    return await service.get_ticket_by_id(ticket_id)


@router.post("", response_model=TicketResponse,status_code=201)
async def create_ticket(
    ticket_create: TicketCreate, service: ITicketDBService = Depends(get_ticket_db_service)
):
    return await service.create_ticket(ticket_create)

@router.delete("/{ticket_id}",status_code=204)
async def delete_ticket(
    ticket_id: str = Path(
            ..., description="Unique Id of Ticket", min_length=8, max_length=20
        ),
        service: ITicketDBService = Depends(get_ticket_db_service),
):
    await service.delete_ticket(ticket_id)

@router.put("/{ticket_id}",response_model=TicketResponse)
async def update_ticket(
    ticket_update:TicketUpdate,
    ticket_id: str = Path(
            ..., description="Unique Id of Ticket", min_length=8, max_length=20
        ),
        service: ITicketDBService = Depends(get_ticket_db_service),
):
    return await service.update_ticket(ticket_id,ticket_update)

@router.patch("/{ticket_id}/status",response_model=TicketResponse)
async def update_ticket_status(
    ticket_update_status:TicketStatusUpdate,
        ticket_id: str = Path(
                ..., description="Unique Id of Ticket", min_length=8, max_length=20
            ),
            service: ITicketDBService = Depends(get_ticket_db_service),
):
    return await service.update_ticket_status(ticket_id,ticket_update_status)