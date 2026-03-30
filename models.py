from database import Base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship

class Employees(Base):
    __tablename__ = 'employees'
    id = Column(Integer,primary_key=True)
    name = Column(String(50))
    age = Column(Integer)
    department = Column(String(50))


