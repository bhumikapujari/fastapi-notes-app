from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from . import models, schemas,hashing,token

import logging
def create_note(db: Session, note: schemas.NoteCreate):
    new_note = models.Note(
        title=note.title,
        content=note.content
    )
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

def get_notes(db: Session): 
    return db.query(models.Note).order_by(models.Note.timestamp.desc()).all()

def update_note(db: Session, note_id: int, updated_note: schemas.NoteCreate):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    note.title = updated_note.title
    note.content = updated_note.content
    db.commit()
    db.refresh(note)
    logging.info(f"Note {note_id} updated")
    return note

def delete_note(db: Session, note_id: int):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    logging.info(f"Note {note_id} deleted")
    return note

def create_user(db: Session, request: schemas.UserCreate):
    hashed_pw = hashing.hash_password(request.password)
    
    existing_user = db.query(models.User).filter(models.User.email == request.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = models.User(
        user_name=request.user_name,
        email=request.email,
        hashed_password=hashed_pw
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    logging.info(f"User {new_user.id} created: {new_user.email}")
    return new_user


def show_user(id: int, db: Session):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    logging.info(f"User {id} retrieved")
    return user


#user login
def user_login(request: schemas.UserLogin, db: Session):
    user = db.query(models.User).filter(models.User.email == request.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid credentials"
        )
    #password verification
    if not hashing.verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect password"
        )

    #token generation
    access_token = token.create_access_token(data={"email": user.email})

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "user_name": user.user_name
    }