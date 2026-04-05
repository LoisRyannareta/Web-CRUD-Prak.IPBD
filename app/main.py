from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
import models
import schemas
from datetime import datetime

app = FastAPI()

# CREATE TABLE
Base.metadata.create_all(bind=engine)


# DB DEPENDENCY
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ROOT
@app.get("/")
def root():
    return {"message": "API jalan 🚀"}


# HEALTH CHECK
@app.get("/health")
def health_check():
    return {"status": "ok"}


# =========================
# AUTHOR (POST)
# =========================
@app.post("/authors")
def create_author(author: schemas.AuthorCreate, db: Session = Depends(get_db)):
    new_author = models.Author(**author.dict())
    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    return new_author


# =========================
# BLOG (POST)
# =========================
@app.post("/blogs/{author_id}")
def create_blog(author_id: int, blog: schemas.BlogCreate, db: Session = Depends(get_db)):
    new_blog = models.Blog(
        judul=blog.judul,
        isi=blog.isi,
        author_id=author_id
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


# =========================
# GET BLOGS (FORMAT SESUAI SOAL 🔥)
# =========================
@app.get("/blogs", response_model=list[schemas.BlogResponse])
def get_blogs(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()

    result = []
    for blog in blogs:
        result.append({
            "id": blog.id,
            "judul": blog.judul,
            "isi": blog.isi,
            "author_id": blog.author.id,
            "author_nama": blog.author.nama,
            "author_nim": blog.author.nim,
            "author_kelas": blog.author.kelas,
            "created_at": blog.created_at,
            "updated_at": blog.updated_at
        })

    return result


# =========================
# PUT BLOG
# =========================
@app.put("/blogs/{blog_id}")
def update_blog(blog_id: int, blog: schemas.BlogUpdate, db: Session = Depends(get_db)):
    db_blog = db.query(models.Blog).filter(models.Blog.id == blog_id).first()

    db_blog.judul = blog.judul
    db_blog.isi = blog.isi
    db_blog.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(db_blog)

    return db_blog