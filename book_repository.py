import random
from uuid import uuid4, UUID
from book_model import Book

def _create_initial_books() -> dict[UUID, Book]:
    _INITIAL_BOOKS_INFO = [
        (1, "Atomic Habits", "James Clear", 2018),
        (2, "Dune", "Frank Herbert", 1965),
        (3, "Project Hail Mary", "Andy Weir", 2021),
        (4, "Thinking, Fast and Slow", "Daniel Kahneman", 2011),
        (5, "The Left Hand of Darkness", "Ursula K. Le Guin", 1969),
    ]

    _BOOK_LIST = [
        Book(
            id=book_info[0],
            title=book_info[1],
            author=book_info[2],
            published_at=book_info[3],
            # aleatoriamente definindo a disponibilidade do livro
            is_available=random.choice([True, False]),
        )
        for book_info in _INITIAL_BOOKS_INFO
    ]

    return {book.id: book for book in _BOOK_LIST}

_BOOKS = _create_initial_books()

def get_by_id(id = int) -> Book | None:
    book = _BOOKS.get(id)
    return book.model_copy() if book is not None else None

def get_all() -> list[Book]:
    return [book.model_copy() for book in _BOOKS.values()]