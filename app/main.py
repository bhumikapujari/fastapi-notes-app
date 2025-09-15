from fastapi import FastAPI
from . import models
from .database import engine
from app.routers import notes


app=FastAPI()
models.Base.metadata.create_all(bind=engine)

app.include_router(notes.router)
