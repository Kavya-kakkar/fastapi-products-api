from faker import Faker
from sqlalchemy.orm import Session
from backend.app.database import SessionLocal, engine
from app.models import Product, Base
import random
from datetime import datetime, timedelta

fake = Faker()

Base.metadata.create_all(bind=engine)

CATEGORIES = ["electronics", "fashion", "books", "home", "sports"]

def generate_products(batch_size=5000, total=200000):
    db: Session = SessionLocal()

    products = []
    for i in range(total):
        product = Product(
            name=fake.name(),
            category=random.choice(CATEGORIES),
            price=round(random.uniform(10, 1000), 2),
            created_at=datetime.utcnow() - timedelta(days=random.randint(0, 1000)),
            updated_at=datetime.utcnow()
        )
        products.append(product)

        # bulk insert in batches
        if len(products) == batch_size:
            db.bulk_save_objects(products)
            db.commit()
            products = []
            print(f"Inserted {i} records")

    if products:
        db.bulk_save_objects(products)
        db.commit()

    db.close()

if __name__ == "__main__":
    generate_products()