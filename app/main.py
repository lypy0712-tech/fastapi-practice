from fastapi import FastAPI, Query, Depends
from pydantic import BaseModel
from datetime import date
from uuid import uuid4
import json


app = FastAPI()

hotels = [
    {
    "address": "S.Rustam str.55, apt. 107",
    "name" : "My Hotel",
    "stars" : 5
    },
]

class SHotels(BaseModel):
    address : str
    name : str
    stars : int

class GetHotelArgs():
    def __init__(self,
        location : str,
        date_from : date,
        date_to : date,
        has_spa : bool | None = False,
        stars : int | None = Query(None, ge=1, le=5)
    ):
        self.location = location
        self.date_from  =date_from
        self.date_to =date_to
        self.has_spa =has_spa
        self.stars =stars

class SBooking(BaseModel):
    id: int
    location : str
    date_from : date
    date_to : date

@app.get("/hotels")
def get_hotels(
   search_args: GetHotelArgs = Depends()
) -> list[SHotels]:
    return search_args

@app.post("/bookings")
def add_booking(payload: SBooking) -> dict:
    id = str(uuid4())
    new_hotel = payload.model_dump()
    hotels[id] = new_hotel
    return new_hotel
    