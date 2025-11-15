from sqlalchemy import select
from app.bookings.models import Bookings
from app.dao.base import BaseDAO
from app.hotels.models import Rooms
from app.database import async_session_maker


class RoomDAO(BaseDAO):
    model = Rooms
    @classmethod
    async def func():
        pass