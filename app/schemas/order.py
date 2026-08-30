from datetime import datetime
from pydantic import BaseModel, ConfigDict


class OrderItemBase(BaseModel):
    menu_id: int
    quantity: int


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemResponse(OrderItemBase):
    id: int
    price: float

    model_config = ConfigDict(from_attributes=True)


class OrderCreate(BaseModel):
    restaurant_id: int
    table_id: int
    items: list[OrderItemCreate]
    ai_transcript: str | None = None


class OrderResponse(BaseModel):
    id: int
    restaurant_id: int
    table_id: int
    status: str
    total_price: float
    ai_transcript: str | None = None
    created_at: datetime
    items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)