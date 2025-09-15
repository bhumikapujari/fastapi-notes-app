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

class UserCreate(BaseModel):
    user_name: str
    email:str
    password: str

class UserLogin(BaseModel):
    email:str
    password: str

class UserOut(BaseModel):
    id: int
    user_name: str
    email:str
    created_at: datetime

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    email:str
    password:str

    class Config:
        orm_mode = True