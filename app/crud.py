from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from . import models, schemas, hashing, token
from app.schemas import NoteCreate
import logging

# -------------------- Public Note Operations --------------------

def create_note(db: Session, note: schemas.NoteCreate):
    new_note = models.Note(
        title=note.title,
        content=note.content
    )
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    logging.info(f"Note created: {new_note.id}")
    return new_note

def get_notes(db: Session):
    notes = db.query(models.Note).order_by(models.Note.timestamp.desc()).all()
    logging.info(f"{len(notes)} notes retrieved")
    return notes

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

# -------------------- User Operations --------------------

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

def user_login(request: schemas.UserLogin, db: Session):
    user = db.query(models.User).filter(models.User.email == request.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid credentials")

    if not hashing.verify_password(request.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect password")

    access_token = token.create_access_token(data={"email": user.email})
    logging.info(f"User {user.id} logged in")

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "user_name": user.user_name
    }

# -------------------- Authenticated Note Operations --------------------

def create_user_note(db: Session, note: NoteCreate, user_id: int):
    new_note = models.Note(
        title=note.title,
        content=note.content,
        user_id=user_id
    )
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    logging.info(f"Note {new_note.id} created for user {user_id}")
    return new_note

def update_user_note(db: Session, note_id: int, note_data: NoteCreate, user_id: int):
    note = db.query(models.Note).filter(models.Note.id == note_id, models.Note.user_id == user_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    note.title = note_data.title
    note.content = note_data.content
    db.commit()
    db.refresh(note)
    logging.info(f"Note {note_id} updated by user {user_id}")
    return note

def delete_user_note(db: Session, note_id: int, user_id: int):
    note = db.query(models.Note).filter(models.Note.id == note_id, models.Note.user_id == user_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()
    logging.info(f"Note {note_id} deleted by user {user_id}")
    return note

def create_note(db: Session, note: NoteCreate):
    new_note = models.Note(**note.dict())
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note  # ✅ This is fine if schema is correct