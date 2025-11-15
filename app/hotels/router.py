
from datetime import date
from fastapi import APIRouter

from app.bookings.dao import BookingDAO
from app.bookings.models import Bookings
from app.hotels.dao import HotelDAO
from app.hotels.models import Hotels


router = APIRouter(
    prefix="/hotels",
    tags=["Отели"]
    )

@router.get("/")
async def get_hotels():
    return await HotelDAO.find_all()
