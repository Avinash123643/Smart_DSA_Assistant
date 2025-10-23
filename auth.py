# api/auth.py
from fastapi import APIRouter, Depends, HTTPException
from core.utils import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/token")
async def token(username: str):
    # NOTE: real implementations must verify username/password
    token = create_access_token(subject=username)
    return {"access_token": token, "token_type": "bearer"}
