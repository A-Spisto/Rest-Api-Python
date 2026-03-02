from app.repositories.user_repository import UserRepository

class UserService:
    def __init__(self, db):
        self.repo = UserRepository(db)

    def list_users(self):
        return self.repo.get_all()

    def register_user(self, username: str):
        return self.repo.create(username)