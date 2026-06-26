from fastapi import APIRouter, Query, Depends
from sqlalchemy.orm import Session
from sqlalchemy import and_, tuple_
from .database import SessionLocal
from .models import Product
from .schemas import ProductOut

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/products", response_model=list[ProductOut])
def get_products(
    limit: int = 10,
    cursor_created_at: str | None = None,
    cursor_id: int | None = None,
    category: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if category:
        query = query.filter(Product.category == category)

    # cursor logic
    if cursor_created_at and cursor_id:
        query = query.filter(
            tuple_(Product.created_at, Product.id) <
            (cursor_created_at, cursor_id)
        )

    query = query.order_by(Product.created_at.desc(), Product.id.desc())

    products = query.limit(limit).all()

    return products