from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from models.engine import get_db
from models.order import Order
from models.product import Product
from models.order_product_link import OrderProductLink
from schema.order import OrderCreateSchema, OrderResponseSchema, OrderProductSchema

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/", response_model=OrderResponseSchema)
def create_order(order_data: OrderCreateSchema, db: Session = Depends(get_db)):
    db_order = Order()
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    order_products = []
    for item in order_data.products:
        product = db.get(Product, item.product_id)
        if not product:
            raise HTTPException(
                status_code=404, detail=f"Product {item.product_id} not found"
            )

        link = OrderProductLink(
            order_id=db_order.id, product_id=product.id, quantity=item.quantity
        )
        db.add(link)

        order_products.append(
            OrderProductSchema(id=product.id, name=product.name, quantity=item.quantity)
        )

    db.commit()
    return OrderResponseSchema(id=db_order.id, products=order_products)


@router.get("/", response_model=list[OrderResponseSchema])
def get_orders(db: Session = Depends(get_db)):
    orders = db.exec(select(Order)).all()
    response = []
    for order in orders:
        products = []
        links = db.exec(
            select(OrderProductLink).where(OrderProductLink.order_id == order.id)
        ).all()
        for link in links:
            product = db.get(Product, link.product_id)
            if product:
                products.append(
                    OrderProductSchema(
                        id=product.id, name=product.name, quantity=link.quantity
                    )
                )

        response.append(OrderResponseSchema(id=order.id, products=products))
    return response
