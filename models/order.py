import uuid
from typing import List

from sqlmodel import Field, Relationship, SQLModel

from models.order_product_link import OrderProductLink


class Order(SQLModel, table=True):
    id: uuid.UUID = Field(primary_key=True, default_factory=uuid.uuid4)
    products: List["Product"] = Relationship(
        back_populates="orders", link_model=OrderProductLink
    )
