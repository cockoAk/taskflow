from fastapi import Depends, Query
from sqlmodel import Field, SQLModel, create_engine, select, Session
from typing import Annotated
import sqlmodel


class UserBase(SQLModel):
    mail: str = Field(index = True)



class UserCreate(UserBase):
    name: str = Field(index = True)
    password: str


class UserLogin(UserBase):
    password: str


class User(UserCreate, table=True):
    id: int = Field(default=None, primary_key=True)


class UserPublic(UserBase):
    id:int
    name: str = Field(index = True)

