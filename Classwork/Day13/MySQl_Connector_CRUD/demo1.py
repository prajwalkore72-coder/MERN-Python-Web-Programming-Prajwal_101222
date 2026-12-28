from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    role: str


@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs"}


@app.get("/users")
def get_users():
    db = get_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SELECT id, name, email, role FROM users")
        return cursor.fetchall()
    finally:
        cursor.close()
        db.close()


@app.get("/users/{user_id}")
def get_user_by_id(user_id: int):
    db = get_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SELECT id, name, email, role FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    finally:
        cursor.close()
        db.close()


@app.post("/users", status_code=201)
def create_user(user: User):
    db = get_connection()
    cursor = db.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (name, email, role) VALUES (%s, %s, %s)",
            (user.name, user.email, user.role),
        )
        db.commit()
        return {"id": cursor.lastrowid, "name": user.name, "email": user.email, "role": user.role}
    finally:
        cursor.close()
        db.close()


@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    db = get_connection()
    cursor = db.cursor()
    try:
        cursor.execute(
            "UPDATE users SET name = %s, email = %s, role = %s WHERE id = %s",
            (user.name, user.email, user.role, user_id),
        )
        db.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="User not found")
        return {"id": user_id, "name": user.name, "email": user.email, "role": user.role}
    finally:
        cursor.close()
        db.close()


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    db = get_connection()
    cursor = db.cursor()
    try:
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        db.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="User not found")
        return {"message": "User deleted", "id": user_id}
    finally:
        cursor.close()
        db.close()
