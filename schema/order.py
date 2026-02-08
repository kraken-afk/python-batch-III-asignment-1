import uuid
from pydantic import BaseModel


class OrderProductSchema(BaseModel):
    id: uuid.UUID
    name: str
    quantity: int


class OrderCreateProductSchema(BaseModel):
    product_id: uuid.UUID
    quantity: int = 1


class OrderCreateSchema(BaseModel):
    products: list[OrderCreateProductSchema]


class OrderResponseSchema(BaseModel):
    id: uuid.UUID
    products: list[OrderProductSchema]
