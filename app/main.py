from fastapi import FastAPI

from app.bookings.routers import router as router_bookings


app = FastAPI()

app.include_router(router_bookings)
