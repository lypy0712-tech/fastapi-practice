from fastapi import APIRouter, HTTPException, status, Depends

from .dao import BookingsDAO
from .schemas import BookingResponse,BookingFilter, BookingFilterResponse
from .models import Bookings

router = APIRouter(
    prefix = "/bookings",
    tags=["Bron"]
)


@router.get("/get_by_id/{booking_id}", response_model=BookingResponse)
async def find_by_id(booking_id: int)-> Bookings:
    query = await BookingsDAO.find_by_id(booking_id)
    if not query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Booking with ID={booking_id} not found ")
    return  query


@router.get("/get_by_filter", response_model=list[BookingResponse])
async def find_by_filter(filters: BookingFilter=Depends())-> list[Bookings] :
    params = filters.model_dump(exclude_none= True)
    query = await BookingsDAO.find_with_filter(params)
    if not query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Bookings not found ")
    return  query


@router.get("", response_model=list[BookingResponse])
async def find_all() -> list[Bookings]:
    query = await BookingsDAO.find_all()
    if not query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Bookings not found ")
    return query
