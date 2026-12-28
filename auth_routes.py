import random
from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel
from database import SessionLocal
from models import User
from auth import hash_password, verify_password, create_access_token, decode_access_token
from redis_client import redis_client

router = APIRouter(prefix="/auth", tags=["auth"])

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str

class VerifyRequest(BaseModel):
    email: str
    code: str
    
@router.post("/register")
def register_req(request: RegisterRequest):
    email = request.email.strip().lower()
    username = request.username.strip()
    if "@" not in email or len(request.password) < 6:
        raise HTTPException(400, detail="check pass or email")
    db = SessionLocal()
    try:
        existing = db.query(User).filter(
            (User.email == email) | (User.username == username)
        ).first()
        if existing:
            raise HTTPException(400, detail="email or username already taken")
        user = User(
            username=username,
            email=email,
            password_hash=hash_password(request.password),
            is_verified=False
        )
        db.add(user)
        db.commit()
    finally:
        db.close()
    code = str(random.randint(100000, 999999))
    redis_client.setex(f"verify:{email}", 300, code)
    print(f"[EMAIL] Code for {email}: {code}")
    return {"message": "Verification code sent to email"}

@router.post("/verify")
def verify_email(request: VerifyRequest):
    email = request.email.strip().lower()
    saved_code = redis_client.get(f"verify:{email}")
    if saved_code is None or saved_code != request.code.strip():
        raise HTTPException(400, detail="Invalid or expired code")
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == email).first()
        if user:
            user.is_verified = True
            db.commit()     
    finally:
        db.close()
    redis_client.delete(f"verify:{email}")
    return {"message": "Email verified successfully"}

class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/login")
def login_into(request: LoginRequest):
    email = request.email.strip().lower()
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == email).first()
        if not user or not verify_password(request.password, user.password_hash):
            raise HTTPException(401, detail="Invalid email or password")
        if not user.is_verified:
            raise HTTPException(403, detail="Please, verify ur email first")
        token = create_access_token(user.id)
        return {"access_token": token,
                "token_type": "bearer",
                "username": user.username
                }
    finally:
        db.close()

@router.get("/me")
def get_me(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, detail="Not authenticated")
    token = authorization.replace("Bearer ", "")
    user_id = decode_access_token(token)
    if not user_id:
        raise HTTPException(401, detail="Invalid token")
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(404, detail="there's no user")
        else:
            return {"id": user_id,
                    "username": user.username,
                    "email": user.email
                    }
    finally:
        db.close()
    

        
        
    

        
        
    