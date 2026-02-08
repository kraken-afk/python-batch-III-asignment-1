import uuid
from pydantic import BaseModel


class ProductRequestSchema(BaseModel):
    name: str
    description: str | None = None
    price: float


class ProductResponseSchema(BaseModel):
    id: uuid.UUID
    name: str
    description: str | None = None
    price: float
