from app.repositories.order_repository import OrderRepository


class OrderService:
    def __init__(self, db):
        self.repo = OrderRepository(db)

    def list_orders(self):
        return self.repo.get_all()

    def place_order(self, product_name: str, amount: float):
        return self.repo.create(product_name, amount)
