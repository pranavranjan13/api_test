from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from typing import List

app = FastAPI()

# In-memory store for registered users (excluding passwords)
registered_users: List[dict] = []

class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8)

class UserPublic(BaseModel):
    username: str
    email: EmailStr

@app.post("/register", summary="Register a new user")
def register(user: UserRegister):
    # Check for duplicate email
    if any(u["email"] == user.email for u in registered_users):
        raise HTTPException(status_code=400, detail="Email already registered.")

    # Store user in memory (exclude password from the public store)
    user_public = {"username": user.username, "email": user.email}
    registered_users.append(user_public)

    return {"message": "User registered successfully.", "user": user_public}

@app.get("/users", response_model=List[UserPublic], summary="List registered users")
def list_users():
    return registered_users