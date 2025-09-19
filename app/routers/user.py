from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, database, crud, auth

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)

get_db = database.get_db
get_current_user = auth.get_current_user

# Register a new user
@router.post("/", response_model=schemas.UserOut)
def create_user(request: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, request)

# Get user by ID
@router.get("/{id}", response_model=schemas.UserOut)
def show_user(id: int, db: Session = Depends(get_db)):
    return crud.show_user(id, db)

# Login and get JWT token
@router.post("/login")
def user_login(request: schemas.UserLogin, db: Session = Depends(get_db)):
    return crud.user_login(request, db)

# Authenticated test route
@router.get("/notes/")
def get_notes(current_user: schemas.TokenData = Depends(get_current_user)):
    return {"message": f"Welcome {current_user.email}, your notes will appear here."}