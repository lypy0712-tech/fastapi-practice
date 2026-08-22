from fastapi import FastAPI

from .bookings.routers import router as router_bookings
from .users.routers import router as router_users


app = FastAPI()

app.include_router(router_users)
app.include_router(router_bookings)
