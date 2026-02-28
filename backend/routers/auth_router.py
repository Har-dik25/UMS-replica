from fastapi import APIRouter, HTTPException, status, Depends

from schemas.auth import UserRegister, UserLogin, Token
from auth import hash_password, verify_password, create_access_token, get_current_user
from local_db import get_user_by_email, create_user, get_user_by_id

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register(user: UserRegister):
    """Register a new user (uses local SQLite)."""
    existing = get_user_by_email(user.email)
    if existing:
        raise HTTPException(status_code=400, detail="User with this email already exists")

    hashed_pw = hash_password(user.password)
    u = create_user(
        email=user.email,
        password=hashed_pw,
        full_name=user.full_name,
        role=user.role,
    )

    access_token = create_access_token(data={
        "sub": str(u["id"]),
        "email": u["email"],
        "role": u["role"],
    })
    return Token(access_token=access_token, user={
        "id": u["id"], "email": u["email"],
        "full_name": u["full_name"], "role": u["role"],
    })


@router.post("/login", response_model=Token)
def login(user: UserLogin):
    """Authenticate a user (uses local SQLite)."""
    db_user = get_user_by_email(user.email)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    access_token = create_access_token(data={
        "sub": str(db_user["id"]),
        "email": db_user["email"],
        "role": db_user["role"],
    })
    return Token(access_token=access_token, user={
        "id": db_user["id"], "email": db_user["email"],
        "full_name": db_user.get("full_name", ""), "role": db_user["role"],
    })


@router.get("/me")
def get_me(current_user=Depends(get_current_user)):
    """Get the current authenticated user's profile."""
    user = get_user_by_id(int(current_user.user_id))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": user["id"],
        "email": user["email"],
        "full_name": user["full_name"],
        "role": user["role"],
    }
