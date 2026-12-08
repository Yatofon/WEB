from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True) # Индекс уже есть
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    
    balance = Column(Integer, default=1000) # Баланс для транзакций
    version = Column(Integer, default=1)    # Для оптимистичной блокировки (конкурентность)

    orders = relationship("Order", back_populates="user")

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Integer)

    user = relationship("User", back_populates="orders")