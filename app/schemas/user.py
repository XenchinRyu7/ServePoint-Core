from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict


# Schema dasar
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: str = "owner"  # super_admin, owner, staff


# Schema untuk Request Register
class UserCreate(UserBase):
    password: str


# Schema untuk Request Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Schema Response User (Tanpa Hashed Password)
class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Schema Response JWT Token
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# Schema Payload di dalam JWT Token
class TokenData(BaseModel):
    user_id: int | None = None