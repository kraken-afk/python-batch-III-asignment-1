from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from models.engine import get_db
from models.product import Product
from schema.product import ProductRequestSchema, ProductResponseSchema
import uuid

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductResponseSchema)
def create_product(product_data: ProductRequestSchema, db: Session = Depends(get_db)):
    db_product = Product.model_validate(product_data)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@router.get("/", response_model=list[ProductResponseSchema])
def get_products(db: Session = Depends(get_db)):
    products = db.exec(select(Product)).all()
    return products


@router.get("/{product_id}", response_model=ProductResponseSchema)
def get_product(product_id: uuid.UUID, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
