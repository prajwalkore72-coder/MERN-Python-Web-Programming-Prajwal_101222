
from fastapi import FastAPI
from database import get_connection

app = FastAPI(title="Course Management System")


def fetch_courses(query):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(query)
        courses = cursor.fetchall()
        return courses
    finally:
        cursor.close()
        connection.close()


@app.get("/")
def home():
    return {"message": "Welcome to Course Management System"}


# Q4: Get all courses
@app.get("/courses")
def get_courses():
    return fetch_courses("SELECT * FROM courses")


# Q5: Get active courses
@app.get("/active-courses")
def get_active_courses():
    return fetch_courses(
        "SELECT * FROM courses WHERE status = 'ACTIVE'"
    )


# Q6: Get inactive courses
@app.get("/inactive-courses")
def get_inactive_courses():
    return fetch_courses(
        "SELECT * FROM courses WHERE status = 'INACTIVE'"
    )


# Q7: Get internship courses
@app.get("/internship-courses")
def get_internship_courses():
    return fetch_courses(
        "SELECT * FROM courses WHERE category = 'INTERNSHIP'"
    )


# Q8: Get affordable courses (fees below 10000)
@app.get("/affordable-courses")
def get_affordable_courses():
    return fetch_courses(
        "SELECT * FROM courses WHERE fees < 10000"
    )


# Q9: Get only course names
@app.get("/course-names")
def get_course_names():
    return fetch_courses(
        "SELECT course_name FROM courses"
    )


# Q10: Get courses sorted by fees
@app.get("/sorted-courses")
def get_sorted_courses():
    return fetch_courses(
        "SELECT * FROM courses ORDER BY fees ASC"
    )
