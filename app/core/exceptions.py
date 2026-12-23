class AppException(Exception):
    status_code = 500
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)

class TicketNotFoundError(AppException):
    status_code = 404
class TicketAlreadyExistsError(AppException):
    status_code = 409
class InvalidTicketOperationError(AppException):
    status_code = 400
