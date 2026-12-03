# Reference / checkpoint file — NOT a starter file to copy-paste from.
#
# Unchanged since Topic 3 — included here too so this folder is a
# complete, runnable checkpoint on its own. Replace "yourpassword" with
# your actual MySQL root password.
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker



load_dotenv()

DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./sql_app.db")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

