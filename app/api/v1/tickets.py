from fastapi import APIRouter, Depends
from app.services.interfaces import ITicketService
from app.dependencies import get_ticket_service
from app.schemas.ticket import TicketResponse

router = APIRouter()

@router.get("",response_model=list[TicketResponse])
def get_all_tickets(
    service: ITicketService = Depends(get_ticket_service)
):
    return service.get_all_tickets()
    