from fastapi import APIRouter, HTTPException
from app.database import users_collection
from app.auth import create_access_token
import hashlib

router = APIRouter()

def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

@router.post("/register")
def register(user: dict):
    user["password"] = hash_password(user["password"])
    users_collection.insert_one(user)
    return {"message": "User registered"}

@router.post("/login")
def login(user: dict):
    db_user = users_collection.find_one({"email": user["email"]})
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if hash_password(user["password"]) != db_user["password"]:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": user["email"]})
    return {"access_token": token}
