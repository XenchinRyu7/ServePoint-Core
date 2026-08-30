from fastapi import APIRouter
from app.api.v1.endpoints import auth, restaurant, menu, order

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(restaurant.router, prefix="/restaurants", tags=["Restaurants"])
api_router.include_router(menu.router, prefix="/menus", tags=["Menus"])
api_router.include_router(order.router, prefix="/orders", tags=["Orders"])