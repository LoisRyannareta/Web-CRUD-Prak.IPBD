from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Author(Base):
    __tablename__ = "Register"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String)
    nim = Column(String, unique=True)
    kelas = Column(String)


class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)
    judul = Column(String)
    isi = Column(Text)
    author_id = Column(Integer, ForeignKey("authors.id"))

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())