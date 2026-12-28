# from app.models.ticket import CreateTicketRequest, TicketPriority
# from app.services.ticket_service import TicketService
# from app.repositories.ticket_repository import TicketRepository


# def cli_main():
#     ticket_repository = TicketRepository()

#     ticket_service = TicketService(ticket_repository=ticket_repository)
#     print("welcome to Support Ticket Management Studio")
#     print("We are here to help you manage your support tickets efficiently.")
#     while True:
#         print("Please Select the correct option to proceed")
#         print("1. Create a new support ticket")
#         print("2. View existing support tickets")
#         print("3. exit")
#         input_option = input("Enter your choice (1, 2, or 3): ")
#         if input_option not in ("1", "2", "3"):
#             print("Invalid option. Please select a valid option.")
#             continue
#         if(input_option == "1"):
#             customer_name = input("Enter your name: ")
#             customer_email = input("Enter your email: ")
#             ticket_title = input("Enter the title of the support ticket: ")
#             ticket_description = input("Enter the description of the support ticket: ")
#             priority = input("Enter the priority of the support ticket By Default it's Medium(Low, Medium, High): ").strip().capitalize() or "Medium"
#             create_ticket_request : CreateTicketRequest = CreateTicketRequest(
#                 customer_name=customer_name,
#                 customer_email=customer_email,
#                 title=ticket_title,
#                 description=ticket_description,
#                 priority=TicketPriority(priority) if priority in TicketPriority.__members__ else TicketPriority.MEDIUM
#             )
#             ticket = ticket_service.create_ticket(create_ticket_request)
#             print(f"Ticket created successfully! Ticket ID: {ticket.ticket_id},\n customerName: {ticket.customer_name},\n customerEmail: {ticket.customer_email},\n title: {ticket.title},\n description: {ticket.description},\n Priority: {ticket.priority},\n Status: {ticket.status},\n Created Date: {ticket.created_date}\n")

#         if(input_option == "2"):
#             return_all_tickets = ticket_service.get_all_tickets()
#             return_all_tickets = sorted(return_all_tickets, key=lambda x: x.created_date, reverse=True)
#             if not return_all_tickets:
#                 print("No tickets found.")
#             else:
#                 print("Existing Support Tickets:\n")
#                 for ticket in return_all_tickets:
#                     print(f" Ticket ID: {ticket.ticket_id},\n customerName: {ticket.customer_name},\n customerEmail: {ticket.customer_email},\n title: {ticket.title},\n description: {ticket.description},\n Priority: {ticket.priority},\n Status: {ticket.status},\n Created Date: {ticket.created_date}\n")
#         if(input_option == "3"):
#             print("Thank you for using Support Ticket Management Studio. Goodbye!")
#             break


# cli_main()