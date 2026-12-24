from fastapi import APIRouter, Depends
from app.services.interfaces import ITicketService
from app.dependencies import get_ticket_service

router = APIRouter()

@router.get("")
async def get_all_tickets(
    service: ITicketService = Depends(get_ticket_service)
):
    return service.get_all_tickets()
    