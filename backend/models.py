#Column, Integer, String, and Boolean are used to define columns and their types (just like fields in a form).

#Base is imported from database.py which you saw earlier — this connects the class to the database system.

from sqlalchemy import Column, Integer, String, Boolean
from database import Base



#You’re creating a Python class called Task.

#Task(Base) means it inherits from Base, so it's a SQLAlchemy model.

#__tablename__ = "tasks" #sets the table name in the database as tasks.
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(Boolean, default=False)



#id: This will be the unique ID for each task (like 1, 2, 3, etc.).

#rimary_key=True: Marks it as the main identifier.

#index=True: Makes searches faster by creating a DB index.