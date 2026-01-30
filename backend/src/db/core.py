from db.models.base import Base
from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import sessionmaker, Session
from typing import Annotated
from fastapi import Depends
import config

engine = create_engine(config.settings.database_url)
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

def get_db():
    database = session_local()
    try:
        yield database
    finally:
        database.close()

DbSession = Annotated[Session, Depends(get_db)]