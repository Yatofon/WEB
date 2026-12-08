from fastapi import FastAPI
from app.core.config import settings
from app.api.users import router as users_router
from app.api.auth import router as auth_router
from app.core.database import Base, engine
import app.models.user

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(users_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "Lab 6 API is running"}