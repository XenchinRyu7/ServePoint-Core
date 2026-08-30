from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import settings
from app.core.database import get_db
from app.models.menu import MenuModel
from app.models.restaurant import RestaurantModel, TableModel
from app.models.user import RestaurantUserModel, UserModel

app = FastAPI(
    title="ServerPoint Core AI Engine",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint to verify that the server is running.
    """
    return {
        "status": "healthy",
        "app_name": settings.app_name,
        "database_configured": bool(settings.DATABASE_URL)
        }


@app.get("/debug/seed-data", tags=["Debug"])
async def get_seed_data(db: AsyncSession = Depends(get_db)):
    """
    Example endpoint to verify seeded data can be read from the database.
    """
    owner = await db.scalar(
        select(UserModel).where(UserModel.email == "owner@kopisenja.com")
    )
    restaurant = await db.scalar(
        select(RestaurantModel).where(RestaurantModel.name == "Kopi Senja Sudirman")
    )

    if owner is None or restaurant is None:
        return {
            "seed_found": False,
            "message": "Seed data belum ditemukan. Jalankan: python -m app.core.seed",
            "owner": owner is not None,
            "restaurant": restaurant is not None,
        }

    restaurant_user = await db.scalar(
        select(RestaurantUserModel).where(
            RestaurantUserModel.user_id == owner.id,
            RestaurantUserModel.restaurant_id == restaurant.id,
        )
    )
    tables = (
        await db.scalars(
            select(TableModel)
            .where(TableModel.restaurant_id == restaurant.id)
            .order_by(TableModel.table_number)
        )
    ).all()
    menus = (
        await db.scalars(
            select(MenuModel)
            .where(MenuModel.restaurant_id == restaurant.id)
            .order_by(MenuModel.category, MenuModel.name)
        )
    ).all()

    return {
        "seed_found": True,
        "owner": {
            "id": owner.id,
            "email": owner.email,
            "full_name": owner.full_name,
            "role": owner.role,
        },
        "restaurant": {
            "id": restaurant.id,
            "name": restaurant.name,
            "address": restaurant.address,
            "subscription_status": restaurant.subscription_status,
        },
        "restaurant_user_linked": restaurant_user is not None,
        "tables": [
            {
                "id": table.id,
                "table_number": table.table_number,
                "device_token": table.device_token,
            }
            for table in tables
        ],
        "menus": [
            {
                "id": menu.id,
                "name": menu.name,
                "price": menu.price,
                "category": menu.category,
                "is_available": menu.is_available,
            }
            for menu in menus
        ],
    }
