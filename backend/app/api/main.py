from app.api.routes import equipments, stretches
from app.core.routing import APIRouter

api_router = APIRouter()
api_router.include_router(equipments.router)
api_router.include_router(stretches.router)
