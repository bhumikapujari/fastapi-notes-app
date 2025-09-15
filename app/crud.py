from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import models, schemas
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


