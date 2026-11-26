import book_repository
from book_model import Book

class InvalidBookIdentifier(Exception):
    code=422

class BookNotFound(Exception):
    code=404

def get_book_by_id(id) -> Book:
    if id is None or not isinstance(id, int) or id < 1:
        raise InvalidBookIdentifier(f"Invalid book identifier: {id}")

    book = book_repository.get_by_id(id)

    if book is None:
        raise BookNotFound(f"Book with id {id} not found")
    
    return book

def get_all_books() -> list[Book]:
    return book_repository.get_all()