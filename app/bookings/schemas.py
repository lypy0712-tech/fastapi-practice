from typing import Optional
from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class BookingResponse(BaseModel):
    room_id: int
    user_id: int
    date_from: date
    date_to: date
    price: int
    total_days: int
    total_cost: int

    model_config = ConfigDict(
        from_attributes = True
    )



class BookingFilter(BaseModel):
    room_id: Optional[int] = Field(None, gt=0, description = "Search by room_id")
    user_id: Optional[int] = Field(None, gt=0, description = "Search by user_id")
    date_from: Optional[date] = Field(None, description="Arrive date")
    date__to: Optional[date] = Field(None, description="Departure date")

    model_config = ConfigDict(
        from_attributes= True
    )
   