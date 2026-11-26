import random
from uuid import uuid4, UUID

def _create_initial_books() -> dict[UUID, Book]:
    _INITIAL_BOOKS_INFO = [
        ("Atomic Habits", "James Clear", 2018),
        ("Dune", "Frank Herbert", 1965),
        ("Project Hail Mary", "Andy Weir", 2021),
        ("Thinking, Fast and Slow", "Daniel Kahneman", 2011),
        ("The Left Hand of Darkness", "Ursula K. Le Guin", 1969),
    ]

    _BOOK_LIST = [
        Book(
            uuid=uuid4(),
            title=title,
            author=author,
            published_at=year,
            is_available=random.choice([True, False]),
        )
        for title, author, year in _INITIAL_BOOKS_INFO
    ]

    return {book.uuid: book for book in _BOOK_LIST}

_BOOKS = _create_initial_books()

def get_by_id(id = str) -> Book | None:
    book = _BOOKS.get(UUID(id))
    return book.model_copy() if book is not None else None