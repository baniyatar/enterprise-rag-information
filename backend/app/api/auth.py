from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt
from app.core.database import SessionLocal
from app.models.user import User
from app.core.config import settings

router = APIRouter()
pwd = CryptContext(schemes=["bcrypt"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register")
def register(email: str, password: str, db: Session = Depends(get_db)):
    hashed = pwd.hash(password)
    user = User(email=email, password=hashed)
    db.add(user)
    db.commit()
    return {"msg": "User created"}

@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == email).first()
    if not user or not pwd.verify(password, user.password):
        return {"error": "Invalid credentials"}
    token = jwt.encode({"sub": user.email}, settings.SECRET_KEY)
    return {"access_token": token}