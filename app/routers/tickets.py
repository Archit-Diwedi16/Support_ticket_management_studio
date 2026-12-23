from fastapi import APIRouter, Depends
from services.ticket_service import TicketService
from dependencies import get_ticket_service

router = APIRouter()

@router.get("")
async def get_tickets(service: TicketService = Depends(get_ticket_service)):
    return await service.get_tickets()