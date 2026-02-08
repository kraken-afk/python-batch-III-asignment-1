from fastapi import FastAPI
from sqlmodel import SQLModel
from models.engine import engine
from routes import product, order
from scalar_fastapi import get_scalar_api_reference
from core.settings import settings

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)


app.include_router(product.router)
app.include_router(order.router)


@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.get("/scalar")
def get_scalar():
    return get_scalar_api_reference(openapi_url=app.openapi_url, title=app.title)
