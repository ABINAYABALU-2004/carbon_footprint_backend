from fastapi import APIRouter, HTTPException
from app.schemas.user_schema import UserRegister, UserLogin
from app.services.auth_service import register_user, login_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


# REGISTER
@router.post("/register")
async def register(user: UserRegister):

    new_user = await register_user(user)

    if not new_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    return {
        "message": "User registered successfully"
    }


# LOGIN
@router.post("/login")
async def login(user: UserLogin):

    user_data = await login_user(user.email, user.password)

    if not user_data:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # safety check
    if isinstance(user_data, str):
        raise HTTPException(
            status_code=500,
            detail="login_user must return dict, not string"
        )

    return {
        "user_id": str(user_data.get("_id")),   # ⭐ important
        "email": user_data.get("email"),
        "role": user_data.get("role"),
        "access_token": user_data.get("token"),
        "token_type": "bearer"
    }