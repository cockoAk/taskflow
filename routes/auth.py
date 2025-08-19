from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from database import get_session
from models.user_model import User, UserCreate, UserPublic, UserLogin
from passlib.context import CryptContext
from jose import jwt

SECRET_KEY = "MI_SECRETO_SUPER_SEGURO"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

auth = APIRouter(prefix="/auth", tags=["Auth"])

# ---------------- SIGNUP ----------------
@auth.post("/signup/", response_model=UserPublic)
def signup(user: UserCreate, session: Session = Depends(get_session)):
    db_user = session.exec(select(User).where(User.mail == user.mail)).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = pwd_context.hash(user.password)
    db_user = User.from_orm(user)
    db_user.password = hashed_password
    
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

@auth.post("/login/")
def login(user: UserLogin, session: Session = Depends(get_session)):
    db_user = session.exec(select(User).where(User.mail == user.mail)).first()
    if not db_user or not pwd_context.verify(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    token = jwt.encode({"sub": db_user.mail}, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}

