from typing import Annotated
from fastapi import FastAPI, HTTPException, Path
from book_model import Book
from book_service import get_book_by_id, get_all_books, BookNotFound

app = FastAPI(title="Arquitetura de Software - Atividade 4")

@app.get("/livros/{id}", response_model=Book)
def get_book(id: Annotated[int, Path(gt=0)]):
    try:
        return get_book_by_id(id)
    except BookNotFound as e:
        raise HTTPException(status_code=e.code, detail=str(e))

@app.get("/livros", response_model=list[Book])
def get_all_books_endpoint():
    return get_all_books()