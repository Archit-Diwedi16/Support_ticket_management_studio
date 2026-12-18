from enum import Enum

class TicketPriority(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class TicketStatus(Enum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

class Ticket:
    ticketId=""
    customerName=""
    customerEmail=""
    tittle=""
    description=""
    priority=TicketPriority.LOW
    status=TicketStatus.OPEN
    createdDate=""
    def __init__(self,ticketId,customerName,customerEmail,tittle,description,priority,status,createdDate):
        self.ticketId=ticketId
        self.customerName=customerName
        self.customerEmail=customerEmail
        self.tittle=tittle
        self.description=description
        self.priority=priority
        self.status=status
        self.createdDate=createdDate