
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection

app = FastAPI()

class User(BaseModel):
    name: str
    email: str
    role: str


@app.get("/")
def home():
    return {"message": "MySQL FastAPI Application Running"}


@app.get("/users")
def get_users():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM users")
        return cursor.fetchall()

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        cursor.close()
        db.close()
