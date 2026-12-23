from fastapi import FastAPI
from routers import tickets

app=FastAPI()

app.include_router(tickets.router,prefix="/tickets",tags=["tickets"])

if __name__ == "__main__":
    #main()
    pass