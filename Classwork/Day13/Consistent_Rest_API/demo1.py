import os
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from pydantic import BaseModel
import uvicorn
from database import get_connection
from utils import error, success

load_dotenv()

app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    role: str


@app.middleware("http")
async def database_middleware(request: Request, call_next):
    db = get_connection()
    request.state.db = db
    try:
        response = await call_next(request)
        return response
    finally:
        db.close()


@app.get("/users")
def get_users(request: Request):
    db = request.state.db
    with db.cursor(dictionary=True) as cursor:
        cursor.execute("SELECT id, name, email, role FROM users")
        users = cursor.fetchall()
    if users:
        return success(users)
    return error("User not found")


if __name__ == "__main__":
    uvicorn.run(
        "demo1:app",
        host="127.0.0.1",
        port=int(os.getenv("PORT", "8002")),
        reload=True,
    )
