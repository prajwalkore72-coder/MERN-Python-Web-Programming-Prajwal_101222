
import time
import asyncio
from fastapi import FastAPI

app = FastAPI()


# =====================================
# Q1 - Synchronous Programming
# =====================================

def get_courses():
    print("Fetching courses...")
    time.sleep(3)

    return ["Python", "ReactJS", "MySQL"]


def synchronous_main():
    print("Application started")

    courses = get_courses()

    print("Courses:", courses)
    print("Application completed")


# =====================================
# Q2 - Asynchronous Programming
# =====================================

async def get_faculty():
    print("Fetching faculty information...")

    await asyncio.sleep(3)

    return ["Amit", "Rahul", "Sneha"]


async def async_main():
    print("Application started")

    faculty = await get_faculty()

    print("Faculty:", faculty)
    print("Application completed")


# =====================================
# Q3 - Sequential and Concurrent Execution
# =====================================

async def get_courses_async():
    await asyncio.sleep(3)
    return ["Python", "ReactJS", "MySQL"]


async def get_faculty_async():
    await asyncio.sleep(2)
    return ["Amit", "Rahul", "Sneha"]


async def get_schedules():
    await asyncio.sleep(4)
    return ["09:00 AM", "11:00 AM", "02:00 PM"]


async def sequential_execution():

    print("\n--- Sequential Execution ---")

    start = time.perf_counter()

    courses = await get_courses_async()
    faculty = await get_faculty_async()
    schedules = await get_schedules()

    end = time.perf_counter()

    print("Courses:", courses)
    print("Faculty:", faculty)
    print("Schedules:", schedules)

    print("Sequential execution time:", round(end - start, 2), "seconds")


async def concurrent_execution():

    print("\n--- Concurrent Execution ---")

    start = time.perf_counter()

    task1 = asyncio.create_task(get_courses_async())
    task2 = asyncio.create_task(get_faculty_async())
    task3 = asyncio.create_task(get_schedules())

    courses, faculty, schedules = await asyncio.gather(
        task1, task2, task3
    )

    end = time.perf_counter()

    print("Courses:", courses)
    print("Faculty:", faculty)
    print("Schedules:", schedules)

    print("Concurrent execution time:", round(end - start, 2), "seconds")


async def q3_main():
    await sequential_execution()
    await concurrent_execution()


# =====================================
# Q4 - Synchronous FastAPI
# =====================================

@app.get("/courses/sync")
def courses_sync():

    print("Synchronous request started")

    time.sleep(3)

    print("Synchronous request completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }


# =====================================
# Q5 - Asynchronous FastAPI
# =====================================

@app.get("/courses/async")
async def courses_async():

    print("Asynchronous request started")

    await asyncio.sleep(3)

    print("Asynchronous request completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }


# =====================================
# Run Q1, Q2 and Q3
# =====================================

if __name__ == "__main__":

    synchronous_main()

    print("\n--- Q2 Asynchronous Execution ---")
    asyncio.run(async_main())

    print("\n--- Q3 Execution Comparison ---")
    asyncio.run(q3_main())
