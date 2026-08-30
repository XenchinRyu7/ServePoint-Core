from datetime import datetime
from pydantic import BaseModel, ConfigDict


class RestaurantBase(BaseModel):
    name: str
    address: str | None = None


class RestaurantCreate(RestaurantBase):
    pass


class RestaurantResponse(RestaurantBase):
    id: int
    subscription_status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TableBase(BaseModel):
    table_number: str


class TableCreate(TableBase):
    pass


class TableResponse(TableBase):
    id: int
    restaurant_id: int
    device_token: str

    model_config = ConfigDict(from_attributes=True)