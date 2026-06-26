from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from app.routes import router
from app.database import engine, get_db
from app import models
from app.schemas import ProductCreate  # make sure this exists

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/products")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = models.Product(
        name=product.name,
        category=product.category,
        price=product.price,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

# Include routes
app.include_router(router)