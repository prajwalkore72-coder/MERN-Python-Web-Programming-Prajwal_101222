from fastapi import FastAPI

app = FastAPI();

courses = [
    {"id": 1, "name": "Python"},
    {"id": 2, "name": "ReactJS"},
    {"id": 3, "name": "MySQL"}
]

@app.get("/")
def home():
    return {"message": "Sunbeam Course Management System"}

@app.get("/courses")
def get_courses():
    return courses