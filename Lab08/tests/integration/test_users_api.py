import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from app.core.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    poolclass=StaticPool # Важно для in-memory БД, чтобы таблицы не удалялись
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def test_create_user_integration():
    response = client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    assert response.status_code == 201
    assert response.json()["name"] == "Alice"

def test_create_user_boundary( ): # Граничное значение (имя из 2 символов)
    response = client.post("/users/", json={"name": "Al", "email": "al@example.com"})
    assert response.status_code == 201

def test_create_user_error_scenario(): # Ошибка валидации
    response = client.post("/users/", json={"name": "A", "email": "invalid-email"})
    assert response.status_code == 422
    
def test_get_users_integration():
    client.post("/users/", json={"name": "Bob", "email": "bob@example.com"})
    response = client.get("/users/")
    assert response.status_code == 200
    assert len(response.json()) >= 1