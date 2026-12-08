from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def create(self, user_data: UserCreate, hashed_password: str) -> User:
        db_user = User(
            name=user_data.name, 
            email=user_data.email,
            hashed_password=hashed_password # Сохраняем хеш в БД
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def get_all(self):
        return self.db.query(User).all()