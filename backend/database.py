#👉 This imports the function to connect to the database.
#SQLAlchemy uses an "engine" to talk to the database.
#Think of it as a bridge between Python and the DB.
from sqlalchemy import create_engine






#👉 This lets you create database models (like a Python class for each table).
#Base will be the base class for all your database models.
#You’ll use this to define your tables later.
from sqlalchemy.ext.declarative import declarative_base




 #This lets you create a session (connection) to the database.
#You need a session to read/write data from/to the DB.
from sqlalchemy.orm import sessionmaker




#This is the database URL.
#sqlite:///./tasks.db means:
#Use SQLite database.
#Store it in a file called tasks.db in the current folder.
#💡 You can later change this to MySQL or PostgreSQL like:
#"mysql+pymysql://username:password@localhost/dbname"
SQLALCHEMY_DATABASE_URL = "sqlite:///./tasks.db"


#👉 This creates the engine (connection tool).
#connect_args={"check_same_thread": False} is needed for SQLite when using it in FastAPI.
#Without this, SQLite throws errors in multithreading environments.
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})


#👉 This creates a session factory.
#You’ll use SessionLocal() to create a DB session.
#autoflush=False means it won’t automatically send changes to the DB unless you say so.
SessionLocal = sessionmaker(bind=engine, autoflush=False)




#👉 This creates the base class for your models (tables).
#When you define a model like class Task(Base):, it knows it's a DB table.
#All models (tables) will inherit from this Base.
Base = declarative_base()
