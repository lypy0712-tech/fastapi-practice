from app.dao.base import BaseDAO
from .models import Bookings


class BookingsDAO(BaseDAO):
   model = Bookings