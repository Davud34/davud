from sqlalchemy.orm import Session
from models import User
from fastapi import HTTPException
from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "secret"
ALGORITHM = "HS256"

def register_user(session: Session, username: str, email: str, password: str):
    user = session.query(User).filter(User.username == username).first()

    if user:
        raise HTTPException(status_code=400, detail="user exists")

    new_user = User(username=username, email=email, password=password)
    session.add(new_user)

    return {"message": "ok"}

def login_user(session: Session, username: str, password: str):
    user = session.query(User).filter(
        User.username == username,
        User.password == password
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="wrong")

    access_token = jwt.encode(
        {"sub": username, "exp": datetime.utcnow() + timedelta(minutes=15)},
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    refresh_token = jwt.encode(
        {"sub": username, "exp": datetime.utcnow() + timedelta(days=7)},
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token
    }

def refresh_user_token(token: str):
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = data.get("sub")

        new_token = jwt.encode(
            {"sub": username, "exp": datetime.utcnow() + timedelta(minutes=15)},
            SECRET_KEY,
            algorithm=ALGORITHM
        )

        return {"access_token": new_token}

    except:
        raise HTTPException(status_code=401, detail="bad token")
