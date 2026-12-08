from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import List

class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserResponse(UserBase):
    id: int
    balance: int
    model_config = ConfigDict(from_attributes=True)

class OrderResponse(BaseModel):
    id: int
    amount: int
    model_config = ConfigDict(from_attributes=True)

class UserWithOrdersResponse(UserResponse):
    orders: List[OrderResponse] = []

class Token(BaseModel):
    access_token: str
    token_type: str