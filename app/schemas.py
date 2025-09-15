from typing import List,Optional
from pydantic import BaseModel
from datetime import datetime



class NoteBase(BaseModel):
    title:str
    content:str 
    class Config:
        orm_mode=True

class NoteCreate(NoteBase):
    pass  # used for incoming data (form/API)

class NoteOut(NoteBase):
    id: int
    timestamp: datetime