from sqlalchemy.orm import Session
from models import Book
from schemas import BookCreate


def get_books(db: Session):
    return db.query(Book).all()


def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()


def create_book(db: Session, book_data: BookCreate):
    new_book = Book(**book_data.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def delete_book(db: Session, book_id: int):
    book = get_book(db, book_id)
    if not book:
        return None

    db.delete(book)
    db.commit()
    return book


def update_book(db: Session, book_id: int, book: BookCreate):
    db_book = get_book(db, book_id)
    if db_book:
        return None
    for key, value in book.dict().items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)

    return db_book

