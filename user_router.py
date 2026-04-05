from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.user_services import get_session, register_user, login_user, refresh_user_token

router = APIRouter(prefix="/users")

@router.post("/register")
def register(username: str, email: str, password: str, session: Session = Depends(get_session)):
    return register_user(session, username, email, password)

@router.post("/login")
def login(username: str, password: str, session: Session = Depends(get_session)):
    return login_user(session, username, password)

@router.post("/refresh")
def refresh(token: str):
    return refresh_user_token(token)
