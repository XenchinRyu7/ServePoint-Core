from pydantic import BaseModel, ConfigDict


class MenuBase(BaseModel):
    name: str
    price: float
    category: str
    is_available: bool = True


class MenuCreate(MenuBase):
    pass


class MenuUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    category: str | None = None
    is_available: bool | None = None


class MenuResponse(MenuBase):
    id: int
    restaurant_id: int

    model_config = ConfigDict(from_attributes=True)