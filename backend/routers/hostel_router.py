"""
Hostel Router
Tables: hostels, hostel_rooms, hostel_allocations
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Hostel"])


# ─── Hostels ────────────────────────────────────────────────────

@router.get("/hostels")
def list_hostels(skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "hostels", skip, limit, search_columns=["name"], search_term=search)

@router.get("/hostels/{id}")
def get_hostel(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "hostels", id)

@router.post("/hostels", status_code=201)
def create_hostel(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "hostels", data)

@router.put("/hostels/{id}")
def update_hostel(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "hostels", id, data)

@router.delete("/hostels/{id}")
def delete_hostel(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "hostels", id)


# ─── Hostel Rooms ───────────────────────────────────────────────

@router.get("/hostel-rooms")
def list_hostel_rooms(hostel_id: int = Query(None), status: str = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if hostel_id: filters["hostel_id"] = hostel_id
    if status: filters["status"] = status
    return get_all(db, "hostel_rooms", skip, limit, filters=filters or None)

@router.get("/hostel-rooms/{id}")
def get_hostel_room(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "hostel_rooms", id)

@router.post("/hostel-rooms", status_code=201)
def create_hostel_room(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "hostel_rooms", data)

@router.put("/hostel-rooms/{id}")
def update_hostel_room(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "hostel_rooms", id, data)

@router.delete("/hostel-rooms/{id}")
def delete_hostel_room(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "hostel_rooms", id)


# ─── Hostel Allocations ─────────────────────────────────────────

@router.get("/hostel-allocations")
def list_hostel_allocations(student_id: int = Query(None), hostel_id: int = Query(None), room_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if hostel_id: filters["hostel_id"] = hostel_id
    if room_id: filters["room_id"] = room_id
    return get_all(db, "hostel_allocations", skip, limit, filters=filters or None)

@router.get("/hostel-allocations/{id}")
def get_hostel_allocation(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "hostel_allocations", id)

@router.post("/hostel-allocations", status_code=201)
def create_hostel_allocation(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "hostel_allocations", data)

@router.put("/hostel-allocations/{id}")
def update_hostel_allocation(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "hostel_allocations", id, data)

@router.delete("/hostel-allocations/{id}")
def delete_hostel_allocation(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "hostel_allocations", id)
