from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from typing import List
from jose import JWTError, jwt

from app.core.database import get_db
from app.schemas.user import UserCreate, UserResponse, UserWithOrdersResponse # <-- Добавили схему с заказами
from app.repositories.user import UserRepository
from app.services.user import UserService
from app.core.security import SECRET_KEY, ALGORITHM
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_user_service(db: Session = Depends(get_db)):
    repo = UserRepository(db)
    return UserService(repo)

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Недействительный токен или пользователь не найден",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    repo = UserRepository(db)
    user = repo.get_by_email(email)
    if user is None:
        raise credentials_exception
    return user

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, service: UserService = Depends(get_user_service)):
    return service.create_user(user)

@router.get("/", response_model=List[UserResponse])
def read_users(service: UserService = Depends(get_user_service)):
    return service.get_users()

@router.get("/me", response_model=UserResponse)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.post("/transfer")
def transfer_money(from_id: int, to_id: int, amount: int, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    repo.transfer_balance(from_id, to_id, amount)
    return {"message": f"Переведено {amount} от {from_id} к {to_id}"}

@router.get("/with-orders", response_model=list[UserWithOrdersResponse])
def get_users_with_orders(db: Session = Depends(get_db)):
    repo = UserRepository(db)
    return repo.get_users_with_orders()

@router.get("/search")
def search_users(name: str, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    return repo.search_by_name(name)