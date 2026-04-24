# El objetivo es crear la conexcion con la data base

import os #Serves to read the surrounding variables
from collections.abc import Generator # Serves to import functions that use yield

from dotenv import load_dotenv #Loads variables from archive .env
from sqlalchemy import create_engine # Creates the connexion with the base of data in SQL
from sqlalchemy.orm import Session, declarative_base, sessionmaker #tools ORM from SQLalchemy

load_dotenv() #Loads the .env archive

DATABASE_URL = os.getenv("DATABASE_URL") # Reads the variable DATABASE_URL from archive .env

if DATABASE_URL is None or DATABASE_URL.strip() == "": # If the variable isn't defined or exists, raise an error
    raise ValueError("DATABASE_URL is not defined in the archive .env")

engine = create_engine( #engine is the principal object with the database
    DATABASE_URL, #URL connexion to my SQL
    pool_pre_ping=True, #Verifies that the connexion is still live before using it
)

SessionLocal= sessionmaker( #SessionLocal is an industry of sessions to work with the database
    bind=engine, #Links the session to the engine
    autoflush=False, #Doesn't send the changes automatically
    autocommit=False, #Doesn't commit automatically
    class_=Session, #Each session will be an instance of Session
)

Base= declarative_base() #Base is the parent class for all SQL tables (user, post, comments & follows)

def get_db() -> Generator[Session, None, None]: #this function serves to open a session to the database annd closes it afterwards
    db= SessionLocal()

    try:
        yield db # Sends the session to the route that it needs
    finally:
        db.close() # ends the session after it is open and mofdified