from fastapi import FastAPI, Query
from pydantic import BaseModel
from datetime import date
from uuid import uuid4
import json


app = FastAPI()

hotels = {}

class SHotels(BaseModel):
    id : str

class SHotelsCreate(SHotels):
    location : str
    date_from : date
    date_to : date
    has_spa : bool | None = False
    stars : int | None = Query(None, ge=1, le=5)

@app.get("/hotels")
def get_hotels():
    return hotels

@app.post("/hotels")
def create_hotel(payload: SHotelsCreate) -> dict:
    id = str(uuid4())
    new_hotel = payload.model_dump()
    hotels[id] = new_hotel
    return new_hotel
    