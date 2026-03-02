from fastapi import FastAPI, Depends, APIRouter
from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine
from app.db.base import   Base

from app.services.order_services import OrderService

# Crea tabelle all'avvio
Base.metadata.create_all(bind=engine)

app = FastAPI()
router = APIRouter()


def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()


@router.get("/orders")
def get_orders(db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.list_orders()

@router.post("/orders")
def create_order(product: str, price: float, db: Session = Depends(get_db)):
    service = OrderService(db)
    return service.place_order(product, price)