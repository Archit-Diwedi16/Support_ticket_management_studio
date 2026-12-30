from fastapi import APIRouter, Depends, Path
from app.dependencies import get_ticket_db_service
from app.schemas.ticket import TicketResponse, TicketCreate, TicketUpdate, TicketStatusUpdate
from app.services.ticket_service_db import TicketDBService

router = APIRouter()


@router.get("", response_model=list[TicketResponse])
def get_all_tickets(service: TicketDBService = Depends(get_ticket_db_service)):
    return service.get_all_tickets()


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket_by_id(
    ticket_id: str = Path(
        ..., description="Unique Id of Ticket", min_length=8, max_length=20
    ),
    service: TicketDBService = Depends(get_ticket_db_service),
):
    return service.get_ticket_by_id(ticket_id)


@router.post("", response_model=TicketResponse,status_code=201)
def create_ticket(
    ticket_create: TicketCreate, service: TicketDBService = Depends(get_ticket_db_service)
):
    return service.create_ticket(ticket_create)

@router.delete("/{ticket_id}",status_code=204)
async def delete_ticket(
    ticket_id: str = Path(
            ..., description="Unique Id of Ticket", min_length=8, max_length=20
        ),
        service: TicketDBService = Depends(get_ticket_db_service),
):
    await service.delete_ticket(ticket_id)

@router.put("/{ticket_id}",response_model=TicketResponse)
def update_ticket(
    ticket_update:TicketUpdate,
    ticket_id: str = Path(
            ..., description="Unique Id of Ticket", min_length=8, max_length=20
        ),
        service: TicketDBService = Depends(get_ticket_db_service),
):
    return service.update_ticket(ticket_id,ticket_update)

@router.patch("/{ticket_id}/status",response_model=TicketResponse)
def update_ticket_status(
    ticket_update_status:TicketStatusUpdate,
        ticket_id: str = Path(
                ..., description="Unique Id of Ticket", min_length=8, max_length=20
            ),
            service: TicketDBService = Depends(get_ticket_db_service),
):
    return service.update_ticket_status(ticket_id,ticket_update_status)