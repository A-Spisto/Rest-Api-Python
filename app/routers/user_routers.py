from typing import List

from fastapi import FastAPI, Depends, APIRouter
from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine
from app.db.base import   Base
from app.schemas.user_schema import UserResponse
from app.services.user_services import UserService

# Crea tabelle all'avvio
Base.metadata.create_all(bind=engine)

app = FastAPI()
router = APIRouter()


# Funzione per ottenere il DB
def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/users", response_model=List[UserResponse])
def get_users(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.list_users()

@router.post("/users", response_model=UserResponse)
def create_user(username: str, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.register_user(username)