from fastapi import FastAPI, Depends, Query, APIRouter
from sqlmodel import Field, SQLModel, create_engine, select, Session
from typing import Annotated
import sqlmodel
from routes import login
from database import create_db_and_tables
from routes.auth import auth


app = FastAPI()
app.include_router(auth)


@app.on_event("startup")
def on_startup():
    create_db_and_tables();
    

@app.get("/")
def hello():
    print("hola mundo");