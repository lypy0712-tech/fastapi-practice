from typing import Any
from app.database import Base
from sqlalchemy import JSON
from sqlalchemy.orm import Mapped, mapped_column

class Hotels(Base):
    __tablename__ = "hotels"

    id : Mapped[int] = mapped_column(primary_key= True)
    name : Mapped[str]
    location : Mapped[str]
    services : Mapped[dict[str, Any] | None] = mapped_column(JSON)
    room_quantity : Mapped[int]
    image_id : Mapped[int | None]