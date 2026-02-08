import uuid
from sqlmodel import SQLModel, Field


class OrderProductLink(SQLModel, table=True):
    order_id: uuid.UUID = Field(foreign_key="order.id", primary_key=True)
    product_id: uuid.UUID = Field(foreign_key="product.id", primary_key=True)
    quantity: int = Field(default=1)
