
from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

# Create FastAPI application
app = FastAPI()


# Create Pydantic User model
class User(BaseModel):
    name: str
    email: str
    role: str


# Q4: Retrieve all users
@app.get("/users")
def get_all_users():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    cursor.close()
    connection.close()

    return users


# Q5: Retrieve ADMIN users
@app.get("/admins")
def get_admins():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE role = %s",
        ("ADMIN",)
    )

    users = cursor.fetchall()

    cursor.close()
    connection.close()

    return users


# Q5: Retrieve STAFF users
@app.get("/staff")
def get_staff():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE role = %s",
        ("STAFF",)
    )

    users = cursor.fetchall()

    cursor.close()
    connection.close()

    return users


# Q5: Retrieve STUDENT users
@app.get("/students")
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE role = %s",
        ("STUDENT",)
    )

    users = cursor.fetchall()

    cursor.close()
    connection.close()

    return users
