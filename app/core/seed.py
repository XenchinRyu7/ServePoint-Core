import asyncio
from app.core.database import AsyncSessionLocal
from app.models.user import UserModel, RestaurantUserModel
from app.models.restaurant import RestaurantModel, TableModel
from app.models.menu import MenuModel

async def seed_database():
    async with AsyncSessionLocal() as session:
        async with session.begin():
            owner = UserModel(
                email="owner@kopisenja.com",
                hashed_password="$2b$12$dummyhashedpasswordexample",
                full_name="Budi Owner",
                role="owner"
            )
            session.add(owner)
            await session.flush()

            restaurant = RestaurantModel(
                name="Kopi Senja Sudirman",
                address="Jl. Jend. Sudirman No. 123, Jakarta",
                subscription_status="active"
            )
            session.add(restaurant)
            await session.flush()

            restaurant_user = RestaurantUserModel(
                user_id=owner.id,
                restaurant_id=restaurant.id
            )
            session.add(restaurant_user)

            table_1 = TableModel(
                restaurant_id=restaurant.id,
                table_number="Meja 01",
                device_token="token_tablet_meja_01_secure_xyz"
            )
            table_2 = TableModel(
                restaurant_id=restaurant.id,
                table_number="Meja 02",
                device_token="token_tablet_meja_02_secure_abc"
            )
            session.add_all([table_1, table_2])

            menu_1 = MenuModel(
                restaurant_id=restaurant.id,
                name="Kopi Susu Aren",
                price=25000.0,
                category="Beverage",
                is_available=True
            )
            menu_2 = MenuModel(
                restaurant_id=restaurant.id,
                name="Nasi Goreng Special",
                price=35000.0,
                category="Food",
                is_available=True
            )
            session.add_all([menu_1, menu_2])

        print("Seeding database berhasil! Data awal restoran, meja, dan menu sudah dimasukkan ke PostgreSQL.")

if __name__ == "__main__":
    asyncio.run(seed_database())