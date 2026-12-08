from fastapi.testclient import TestClient
from main import app, fake_db
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    fake_db.clear()

def test_create_user_success():
    response = client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    assert response.status_code == 201

def test_create_user_invalid_email():
    response = client.post("/users", json={"name": "Alice", "email": "not-an-email"})
    assert response.status_code == 422 

def test_create_user_short_name():
    response = client.post("/users", json={"name": "A", "email": "alice@example.com"})
    assert response.status_code == 422

def test_create_duplicate_email():
    client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    response = client.post("/users", json={"name": "Bob", "email": "alice@example.com"})
    assert response.status_code == 409 # Conflict