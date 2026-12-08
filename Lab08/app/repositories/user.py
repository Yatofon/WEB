from sqlalchemy.orm import Session, joinedload
from app.models.user import User
from app.schemas.user import UserCreate
from fastapi import HTTPException

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def get_all(self):
        return self.db.query(User).all()

    def create(self, user_data: UserCreate, hashed_password: str) -> User:
        db_user = User(
            name=user_data.name, 
            email=user_data.email,
            hashed_password=hashed_password
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def transfer_balance(self, from_user_id: int, to_user_id: int, amount: int):
        from_user = self.db.query(User).filter(User.id == from_user_id).first()
        to_user = self.db.query(User).filter(User.id == to_user_id).first()

        if not from_user or not to_user:
            raise HTTPException(404, "Пользователь не найден")
        if from_user.balance < amount:
            raise HTTPException(400, "Недостаточно средств")

        try:
            from_user.balance -= amount
            to_user.balance += amount
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise HTTPException(500, "Ошибка транзакции")

    def get_users_with_orders(self):
        return self.db.query(User).options(joinedload(User.orders)).all()

    def search_by_name(self, name: str):
        return self.db.query(User).filter(User.name.ilike(f"%{name}%")).all()