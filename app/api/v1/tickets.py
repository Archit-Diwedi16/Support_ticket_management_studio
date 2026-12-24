from fastapi import APIRouter, Depends, Path
from app.services.interfaces import ITicketService
from app.dependencies import get_ticket_service
from app.schemas.ticket import TicketResponse, TicketCreate

router = APIRouter()


@router.get("", response_model=list[TicketResponse])
def get_all_tickets(service: ITicketService = Depends(get_ticket_service)):
    return service.get_all_tickets()


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket_by_id(
    ticket_id: str = Path(
        ..., description="Unique Id of Ticket", min_length=8, max_length=20
    ),
    service: ITicketService = Depends(get_ticket_service),
):
    return service.get_ticket_by_id(ticket_id)


@router.post("", response_model=TicketResponse,status_code=201)
def create_ticket(
    ticket_create: TicketCreate, service: ITicketService = Depends(get_ticket_service)
):
    return service.create_ticket(ticket_create)

@router.delete("/{ticket_id}",response_model=bool)
def delete_ticket(
    ticket_id: str = Path(
            ..., description="Unique Id of Ticket", min_length=8, max_length=20
        ),
        service: ITicketService = Depends(get_ticket_service),
):
    return service.delete_ticket(ticket_id)