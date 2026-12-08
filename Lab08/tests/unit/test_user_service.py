import pytest
from unittest.mock import MagicMock
from fastapi import HTTPException

from app.services.user import UserService
from app.schemas.user import UserCreate

def test_create_user_success():
    mock_repo = MagicMock()
    mock_repo.get_by_email.return_value = None
    
    service = UserService(mock_repo)
    user_data = UserCreate(name="Test", email="test@mail.ru")
    
    service.create_user(user_data)
    
    mock_repo.create.assert_called_once_with(user_data)

def test_create_user_duplicate_email():
    mock_repo = MagicMock()
    mock_repo.get_by_email.return_value = {"id": 1, "email": "test@mail.ru"}
    
    service = UserService(mock_repo)
    user_data = UserCreate(name="Test", email="test@mail.ru")
    
    with pytest.raises(HTTPException) as exc_info:
        service.create_user(user_data)
    
    assert exc_info.value.status_code == 409
    mock_repo.create.assert_not_called()