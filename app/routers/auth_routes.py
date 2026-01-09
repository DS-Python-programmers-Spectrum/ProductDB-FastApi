from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User
from app.auth import verify_password, create_access_token
from app.schemas import LoginRequest

router = APIRouter()
from fastapi import APIRouter, HTTPException
from app.schemas import LoginRequest
from app.database import SessionLocal
from app.models import User
from app.auth import verify_password, create_access_token

router = APIRouter()
@router.post("/login")
def login(data: LoginRequest):
    db = SessionLocal[data.company]()
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username, "company": data.company})
    return {"access_token": token, "token_type": "bearer"}
