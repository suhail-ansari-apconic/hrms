from typing import Annotated
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from fastapi import Depends
from db.base import Base

DATABASE_URL = "sqlite:///hrms.db"
engine = create_engine(DATABASE_URL, echo=True)

def create_and_init_db():
    Base.metadata.create_all(bind=engine)

def get_session():
  with Session(engine) as session:
      yield session

SessionDep = Annotated[Session, Depends(get_session)]
