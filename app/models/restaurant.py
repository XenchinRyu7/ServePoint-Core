from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

class RestaurantModel(Base):
    __tablename__ = "restaurants"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150), index=True)
    address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    subscription_status: Mapped[str] = mapped_column(String(50), default="active")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    users: Mapped[list["RestaurantUserModel"]] = relationship("RestaurantUserModel", back_populates="restaurant", cascade="all, delete-orphan")
    tables: Mapped[list["TableModel"]] = relationship("TableModel", back_populates="restaurant", cascade="all, delete-orphan")
    menus: Mapped[list["MenuModel"]] = relationship("MenuModel", back_populates="restaurant", cascade="all, delete-orphan")


class TableModel(Base):
    __tablename__ = "tables"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    restaurant_id: Mapped[int] = mapped_column(Integer, ForeignKey("restaurants.id", ondelete="CASCADE"))
    table_number: Mapped[str] = mapped_column(String(50))
    device_token: Mapped[str] = mapped_column(String(255), unique=True, index=True)

    restaurant: Mapped[RestaurantModel] = relationship("RestaurantModel", back_populates="tables")
