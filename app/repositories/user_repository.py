from sqlalchemy.orm import Session
from app.models.user import User

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(User).all()

    def create(self, username: str):
        new_user = User(username=username)
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        return new_user