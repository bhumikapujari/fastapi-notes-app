from fastapi import APIRouter, Depends, status,Response
from typing import List
from sqlalchemy.orm import Session
from .. import schemas, database, crud
import logging

router=APIRouter(
    tags=["Notes"],
    prefix="/notes")
get_db=database.get_db


@router.get("/", response_model=List[schemas.NoteOut])
def all_notes(db: Session = Depends(get_db)):
    return crud.get_notes(db)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.NoteOut)
def create_note(request: schemas.NoteCreate, db: Session = Depends(get_db)):
    return crud.create_note(db=db, note=request)

@router.put("/{id}", response_model=schemas.NoteOut)
def update_note(id: int, request: schemas.NoteCreate, db: Session = Depends(get_db)):
    return crud.update_note(db=db, note_id=id, updated_note=request)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(id: int, db: Session = Depends(get_db)):
    crud.delete_note(db=db, note_id=id)
    logging.info(f"Note {id} deleted via API")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
