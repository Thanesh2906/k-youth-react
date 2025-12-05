# 07_database/main.py
# Database integration with SQLAlchemy

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./books.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# SQLAlchemy model
class BookDB(Base):
    __tablename__ = "books"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    author = Column(String, index=True)
    description = Column(String)
    price = Column(Float)
    in_stock = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic models
class BookBase(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    price: float
    in_stock: bool = True

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    in_stock: Optional[bool] = None

class BookResponse(BookBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# FastAPI app
app = FastAPI(
    title="Database Integration Example",
    description="Learning FastAPI - SQLAlchemy Database Integration",
    version="1.0.0"
)

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD operations
@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = BookDB(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@app.get("/books", response_model=List[BookResponse])
def get_books(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    books = db.query(BookDB).offset(skip).limit(limit).all()
    return books

@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book_update: BookUpdate, db: Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    update_data = book_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(book, field, value)
    
    db.commit()
    db.refresh(book)
    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    db.delete(book)
    db.commit()
    return {"message": f"Book '{book.title}' deleted successfully"}

# Search functionality
@app.get("/books/search/{query}", response_model=List[BookResponse])
def search_books(query: str, db: Session = Depends(get_db)):
    books = db.query(BookDB).filter(
        BookDB.title.contains(query) | BookDB.author.contains(query)
    ).all()
    return books

# Filter by author
@app.get("/books/author/{author}", response_model=List[BookResponse])
def get_books_by_author(author: str, db: Session = Depends(get_db)):
    books = db.query(BookDB).filter(BookDB.author.contains(author)).all()
    return books

# Get statistics
@app.get("/books/stats/summary")
def get_book_stats(db: Session = Depends(get_db)):
    total_books = db.query(BookDB).count()
    if total_books == 0:
        return {"message": "No books in database"}
    
    books = db.query(BookDB).all()
    total_value = sum(book.price for book in books)
    avg_price = total_value / total_books
    
    in_stock_count = db.query(BookDB).filter(BookDB.in_stock == True).count()
    
    return {
        "total_books": total_books,
        "books_in_stock": in_stock_count,
        "books_out_of_stock": total_books - in_stock_count,
        "total_inventory_value": round(total_value, 2),
        "average_price": round(avg_price, 2)
    }

# Run with: uvicorn main:app --reload