from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, database, models, hashing
from . import crud as user_repository

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)

get_db = database.get_db

@router.post("/", response_model=schemas.UserOut)
def create_user(request: schemas.UserCreate, db: Session = Depends(get_db)):
    return user_repository.create_user(request, db)

@router.get("/{id}", response_model=schemas.UserOut)
def show_user(id: int, db: Session = Depends(get_db)):
    return user_repository.show_user(id, db)

@router.post("/login")
def user_login(request: schemas.UserLogin, db: Session = Depends(get_db)):
    return user_repository.user_login(request, db)