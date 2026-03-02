from sqlalchemy.orm import Session
from app.models.order import Order

class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Order).all()

    def create(self, product_name: str, amount: float):
        new_order = Order(product_name=product_name, amount=amount)
        self.db.add(new_order)
        self.db.commit()
        self.db.refresh(new_order)
        return new_order