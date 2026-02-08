import uuid
from typing import List, TYPE_CHECKING

from sqlmodel import Field, Relationship, SQLModel

from models.order_product_link import OrderProductLink

if TYPE_CHECKING:
    from models.order import Order


class Product(SQLModel, table=True):
    id: uuid.UUID = Field(primary_key=True, default_factory=uuid.uuid4)
    name: str = Field()
    description: str = Field()
    price: float = Field()

    orders: List["Order"] = Relationship(
        back_populates="products", link_model=OrderProductLink
    )
