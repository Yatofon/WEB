from fastapi import HTTPException, status
from app.repositories.user import UserRepository
from app.schemas.user import UserCreate

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create_user(self, user_data: UserCreate):
        existing_user = self.repo.get_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Пользователь с таким email уже существует"
            )
        return self.repo.create(user_data)

    def get_users(self):
        return self.repo.get_all()