import os
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

class Base(DeclarativeBase):
    pass

def database_url():
    return os.environ['DATABASE_URL']

def sessions():
    return sessionmaker(bind=create_engine(database_url(), pool_pre_ping=True))
