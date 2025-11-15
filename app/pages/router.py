from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from app.hotels.router import get_hotels


router = APIRouter(
    prefix="/pages",
    tags=["Фронтенд"],
)

templates = Jinja2Templates(directory="app/templates")

@router.get("/hotels/")
async def get_hotels_pages(request: Request, hotels=Depends(get_hotels)) :
    return templates.TemplateResponse(
        request=request,
        name="hotels.html",
        context={"hotels": hotels}
        )