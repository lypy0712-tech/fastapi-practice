from app.database import Base
from sqlalchemy import ForeignKey, String, JSON
from sqlalchemy.orm import Mapped, mapped_column

class Rooms(Base):
    __tablename__ = 'rooms'

    id: Mapped[int] = mapped_column(primary_key=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"))
    name:Mapped[str] = mapped_column(String(100))
    description:Mapped[str] = mapped_column(String(150))
    price: Mapped[int]
    services: Mapped[list] = mapped_column(JSON)
    quantity: Mapped[int]
    image_id: Mapped[int]