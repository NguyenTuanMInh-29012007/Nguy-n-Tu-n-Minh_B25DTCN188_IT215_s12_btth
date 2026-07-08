from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base


Base = declarative_base()

class LearnningModel(Base):
    __tablename__ = 'Leaning'
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    subject = Column(String(255), nullable=False)
    document_type = Column(String(255), nullable=False)
    file_url = Column(String(255), nullable=False)

