from datetime import date
from app.database import Base
from sqlalchemy import JSON, ForeignKey, Computed, Integer
from sqlalchemy.orm import Mapped, mapped_column

class Bookings(Base):
    __tablename__ = "bookings"

    id : Mapped[int] = mapped_column(primary_key= True)
    name : Mapped[str | None]
    room_id : Mapped[int] = mapped_column(ForeignKey("rooms.id"))
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id"))
    date_from: Mapped[date] 
    date_to: Mapped[date]
    price: Mapped[int]
    total_cost: Mapped[int] = mapped_column(Integer, Computed("(date_to - date_from) * price"))
    total_days: Mapped[int] = mapped_column(Integer, Computed("date_to - date_from"))