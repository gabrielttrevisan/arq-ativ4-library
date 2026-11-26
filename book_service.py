import book_repository
from book_model import Book

# coloquei um atributo chamado "code" para representar o
# status code retornado pela API

class BookNotFound(Exception):
    code=404

def get_book_by_id(id) -> Book:
    book = book_repository.get_by_id(id)

    if book is None:
        raise BookNotFound(f"Book with id {id} not found")
    
    return book

def get_all_books() -> list[Book]:
    return book_repository.get_all()