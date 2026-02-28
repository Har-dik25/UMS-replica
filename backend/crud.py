"""
Generic CRUD operations for any Supabase table.
All routers use these to avoid code duplication across 50 tables.
"""
from fastapi import HTTPException
from supabase import Client
from typing import Optional


def get_all(
    db: Client,
    table: str,
    skip: int = 0,
    limit: int = 50,
    filters: Optional[dict] = None,
    search_columns: Optional[list] = None,
    search_term: Optional[str] = None,
    order_by: str = "id",
    order_desc: bool = False,
):
    """Fetch rows from a table with optional filtering, search, and pagination."""
    query = db.table(table).select("*", count="exact")

    if filters:
        for key, value in filters.items():
            if value is not None:
                query = query.eq(key, value)

    if search_term and search_columns:
        or_clause = ",".join(f"{col}.ilike.%{search_term}%" for col in search_columns)
        query = query.or_(or_clause)

    query = query.order(order_by, desc=order_desc).range(skip, skip + limit - 1)
    result = query.execute()
    return {"data": result.data, "count": result.count or len(result.data)}


def get_one(db: Client, table: str, record_id: int):
    """Fetch a single row by ID."""
    result = db.table(table).select("*").eq("id", record_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail=f"Record not found in {table}")
    return result.data[0]


def create_one(db: Client, table: str, data: dict):
    """Insert a single row."""
    # Convert date objects to ISO strings
    cleaned = _serialize(data)
    result = db.table(table).insert(cleaned).execute()
    if not result.data:
        raise HTTPException(status_code=500, detail=f"Failed to create record in {table}")
    return result.data[0]


def update_one(db: Client, table: str, record_id: int, data: dict):
    """Update a single row by ID."""
    # Verify existence
    get_one(db, table, record_id)
    cleaned = _serialize(data)
    if not cleaned:
        raise HTTPException(status_code=400, detail="No fields to update")
    result = db.table(table).update(cleaned).eq("id", record_id).execute()
    if not result.data:
        raise HTTPException(status_code=500, detail=f"Failed to update record in {table}")
    return result.data[0]


def delete_one(db: Client, table: str, record_id: int):
    """Delete a single row by ID."""
    get_one(db, table, record_id)
    db.table(table).delete().eq("id", record_id).execute()
    return {"message": f"Record deleted from {table}"}


def get_by_field(db: Client, table: str, field: str, value, select: str = "*"):
    """Fetch rows matching a specific field value."""
    result = db.table(table).select(select).eq(field, value).execute()
    return {"data": result.data, "count": len(result.data)}


def _serialize(data: dict) -> dict:
    """Remove None values and convert dates to ISO strings."""
    cleaned = {}
    for k, v in data.items():
        if v is None:
            continue
        if hasattr(v, "isoformat"):
            cleaned[k] = v.isoformat()
        else:
            cleaned[k] = v
    return cleaned
