"""
Admin Router
Tables: roles, permissions, role_permissions, audit_logs
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Admin"])


# ─── Roles ──────────────────────────────────────────────────────

@router.get("/roles")
def list_roles(skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "roles", skip, limit)

@router.get("/roles/{id}")
def get_role(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "roles", id)

@router.post("/roles", status_code=201)
def create_role(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "roles", data)

@router.put("/roles/{id}")
def update_role(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "roles", id, data)

@router.delete("/roles/{id}")
def delete_role(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "roles", id)


# ─── Permissions ────────────────────────────────────────────────

@router.get("/permissions")
def list_permissions(skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "permissions", skip, limit)

@router.get("/permissions/{id}")
def get_permission(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "permissions", id)

@router.post("/permissions", status_code=201)
def create_permission(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "permissions", data)

@router.delete("/permissions/{id}")
def delete_permission(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "permissions", id)


# ─── Role Permissions ───────────────────────────────────────────

@router.get("/role-permissions")
def list_role_permissions(role_id: int = Query(None), permission_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if role_id: filters["role_id"] = role_id
    if permission_id: filters["permission_id"] = permission_id
    return get_all(db, "role_permissions", skip, limit, filters=filters or None)

@router.get("/role-permissions/{id}")
def get_role_permission(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "role_permissions", id)

@router.post("/role-permissions", status_code=201)
def create_role_permission(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "role_permissions", data)

@router.delete("/role-permissions/{id}")
def delete_role_permission(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "role_permissions", id)


# ─── Audit Logs ─────────────────────────────────────────────────

@router.get("/audit-logs")
def list_audit_logs(
    user_id: int = Query(None),
    action: str = Query(None),
    skip: int = 0, limit: int = 50,
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if user_id: filters["user_id"] = user_id
    if action: filters["action"] = action
    return get_all(db, "audit_logs", skip, limit, filters=filters or None, order_desc=True)

@router.get("/audit-logs/{id}")
def get_audit_log(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "audit_logs", id)

@router.post("/audit-logs", status_code=201)
def create_audit_log(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "audit_logs", data)
