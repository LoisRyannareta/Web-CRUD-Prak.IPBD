from pydantic import BaseModel
from datetime import datetime


# AUTHOR
class AuthorCreate(BaseModel):
    nama: str
    nim: str
    kelas: str


# BLOG
class BlogCreate(BaseModel):
    judul: str
    isi: str


class BlogUpdate(BaseModel):
    judul: str
    isi: str


# RESPONSE SESUAI SOAL
class BlogResponse(BaseModel):
    id: int
    judul: str
    isi: str
    author_id: int
    author_nama: str
    author_nim: str
    author_kelas: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True