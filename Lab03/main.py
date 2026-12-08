from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, EmailStr
from typing import List
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title="Lab 3 - Validation & Errors")

class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя пользователя")
    email: EmailStr = Field(..., description="Электронная почта")

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: int

fake_db = {}
current_id = 1

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning(f"Ошибка валидации на {request.url}: {exc.errors()}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": "Ошибка валидации данных",
            "details": exc.errors()
        },
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Внутренняя ошибка сервера на {request.url}: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "Внутренняя ошибка сервера", "message": "Пожалуйста, попробуйте позже"},
    )


@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    global current_id
    for u in fake_db.values():
        if u["email"] == user.email:
            logger.warning(f"Попытка создать пользователя с существующим email: {user.email}")
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, 
                detail="Пользователь с таким email уже существует"
            )
            
    new_user = {"id": current_id, **user.model_dump()}
    fake_db[current_id] = new_user
    current_id += 1
    logger.info(f"Создан пользователь ID={new_user['id']}")
    return new_user

@app.get("/users", response_model=List[UserResponse])
def get_users():
    return list(fake_db.values())

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    if user_id not in fake_db:
        logger.warning(f"Запрошен несуществующий пользователь ID={user_id}")
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return fake_db[user_id]

@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate):
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
        
    for u_id, u in fake_db.items():
        if u["email"] == user.email and u_id != user_id:
            raise HTTPException(status_code=409, detail="Этот email уже занят другим пользователем")

    updated_user = {"id": user_id, **user.model_dump()}
    fake_db[user_id] = updated_user
    return updated_user

@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    del fake_db[user_id]
    return None

@app.get("/trigger-500")
def trigger_error():
    logger.error("Сгенерирована тестовая 500 ошибка!")
    raise Exception("Искусственная ошибка для проверки логирования")