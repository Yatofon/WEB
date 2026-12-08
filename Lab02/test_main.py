from fastapi.testclient import TestClient
from main import app, fake_db
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    fake_db.clear()

def test_create_user():
    response = client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    assert response.status_code == 201
    assert response.json()["name"] == "Alice"
    assert response.json()["id"] == 1

def test_get_users():
    client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    response = client.get("/users")
    assert response.status_code == 200
    assert len(response.json()) == 1

def test_get_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 404

def test_update_user():
    create_response = client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    user_id = create_response.json()["id"]
    
    response = client.put(f"/users/{user_id}", json={"name": "Alice Smith", "email": "alice.smith@example.com"})
    assert response.status_code == 200
    assert response.json()["name"] == "Alice Smith"

def test_delete_user():
    create_response = client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    user_id = create_response.json()["id"]
    
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204
    
    assert client.get(f"/users/{user_id}").status_code == 404