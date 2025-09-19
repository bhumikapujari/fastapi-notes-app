from fastapi import APIRouter, Depends, status, Response, HTTPException
from typing import List
from sqlalchemy.orm import Session
from app import models
from app.auth import get_current_user
from .. import schemas, database, crud
import logging

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

get_db = database.get_db

# -------------------- Public Notes --------------------

@router.get("/", response_model=List[schemas.NoteOut])
def all_notes(db: Session = Depends(get_db)):
    """Fetch all notes (public access)"""
    return crud.get_notes(db)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.NoteOut)
def create_note(request: schemas.NoteCreate, db: Session = Depends(get_db)):
    """Create a public note"""
    return crud.create_note(db=db, note=request)

@router.put("/{id}", response_model=schemas.NoteOut)
def update_note(id: int, note_update: schemas.NoteCreate, db: Session = Depends(get_db)):
    """Update a public note by ID"""
    return crud.update_note(db=db, note_id=id, updated_note=note_update)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(id: int, db: Session = Depends(get_db)):
    """Delete a public note by ID"""
    crud.delete_note(db=db, note_id=id)
    logging.info(f"Note {id} deleted via API")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# -------------------- Authenticated User Notes --------------------

@router.get("/user/notes/", response_model=List[schemas.NoteOut])
def get_user_notes(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Fetch notes belonging to the authenticated user"""
    notes = db.query(models.Note).filter(models.Note.user_id == current_user.id).all()
    logging.info(f"User {current_user.id} fetched {len(notes)} notes")
    return notes

@router.post("/user/notes/", response_model=schemas.NoteOut, status_code=status.HTTP_201_CREATED)
def post_user_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Create a note for the authenticated user"""
    created_note = crud.create_user_note(db, note, current_user.id)
    logging.info(f"User {current_user.id} created note {created_note.id}")
    return created_note

@router.put("/user/notes/{id}", response_model=schemas.NoteOut)
def update_user_note(
    id: int,
    note_update: schemas.NoteCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Update a user's note by ID"""
    updated_note = crud.update_user_note(db, id, note_update, current_user.id)
    logging.info(f"User {current_user.id} updated note {id}")
    return updated_note

@router.delete("/user/notes/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_note(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Delete a user's note by ID"""
    crud.delete_user_note(db, id, current_user.id)
    logging.info(f"User {current_user.id} deleted note {id}")
    return Response(status_code=status.HTTP_204_NO_CONTENT)