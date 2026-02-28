"""
Library Router
Tables: books, book_authors, book_categories, book_issues, book_returns
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Library"])


# ─── Books ──────────────────────────────────────────────────────

@router.get("/books")
def list_books(skip: int = 0, limit: int = 50, search: str = Query(None), category_id: int = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"category_id": category_id} if category_id else None
    return get_all(db, "books", skip, limit, filters=filters, search_columns=["title", "isbn"], search_term=search)

@router.get("/books/{id}")
def get_book(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "books", id)

@router.post("/books", status_code=201)
def create_book(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "books", data)

@router.put("/books/{id}")
def update_book(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "books", id, data)

@router.delete("/books/{id}")
def delete_book(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "books", id)


# ─── Book Authors ───────────────────────────────────────────────

@router.get("/book-authors")
def list_book_authors(book_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"book_id": book_id} if book_id else None
    return get_all(db, "book_authors", skip, limit, filters=filters)

@router.get("/book-authors/{id}")
def get_book_author(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "book_authors", id)

@router.post("/book-authors", status_code=201)
def create_book_author(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "book_authors", data)

@router.delete("/book-authors/{id}")
def delete_book_author(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "book_authors", id)


# ─── Book Categories ────────────────────────────────────────────

@router.get("/book-categories")
def list_book_categories(skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "book_categories", skip, limit, search_columns=["name"], search_term=search)

@router.get("/book-categories/{id}")
def get_book_category(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "book_categories", id)

@router.post("/book-categories", status_code=201)
def create_book_category(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "book_categories", data)

@router.put("/book-categories/{id}")
def update_book_category(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "book_categories", id, data)

@router.delete("/book-categories/{id}")
def delete_book_category(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "book_categories", id)


# ─── Book Issues ────────────────────────────────────────────────

@router.get("/book-issues")
def list_book_issues(student_id: int = Query(None), book_id: int = Query(None), status: str = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if book_id: filters["book_id"] = book_id
    if status: filters["status"] = status
    return get_all(db, "book_issues", skip, limit, filters=filters or None, order_desc=True)

@router.get("/book-issues/{id}")
def get_book_issue(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "book_issues", id)

@router.post("/book-issues", status_code=201)
def create_book_issue(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "book_issues", data)

@router.put("/book-issues/{id}")
def update_book_issue(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "book_issues", id, data)


# ─── Book Returns ───────────────────────────────────────────────

@router.get("/book-returns")
def list_book_returns(book_issue_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"book_issue_id": book_issue_id} if book_issue_id else None
    return get_all(db, "book_returns", skip, limit, filters=filters, order_desc=True)

@router.get("/book-returns/{id}")
def get_book_return(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "book_returns", id)

@router.post("/book-returns", status_code=201)
def create_book_return(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "book_returns", data)
