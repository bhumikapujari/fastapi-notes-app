from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class NoteBase(BaseModel):
    title: str
    content: str

    class Config:
        from_attributes = True  # Pydantic v2

class NoteCreate(NoteBase):
    pass

class NoteOut(BaseModel):
    id: int
    title: str
    content: str
    timestamp: datetime
    user_id: Optional[int] = None

    class Config:
        from_attributes = True  # ✅ Required for Pydantic v2


class UserCreate(BaseModel):
    user_name: str
    email: str
    password: str

class UserOut(BaseModel):
    id: int
    user_name: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: str
    password: str

class TokenData(BaseModel):
    email: str