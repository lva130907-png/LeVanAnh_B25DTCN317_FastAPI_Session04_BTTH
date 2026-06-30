from fastapi import FastAPI, Query

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
async def full_course():
    return {
    "message": "Lấy danh sách khóa học thành công",
    "data": courses
    }

@app.get("/courses/search")
async def search_course(mode: str = Query(None) , category: str = Query(None)):
    if not mode and not category:
        return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
        }
    
    result = courses
    
    if mode:
        result = [course for course in result if course["mode"] == mode]
    
    if category:
        result = [course for course in result if course["category"] == category]

    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": result
    }

@app.get("/courses/{course_id}")
async def find_course(course_id : int):
    for course in courses:
        if course["id"] == course_id:
            return {
            "message": "Tìm thấy khóa học",
            "data": course
            }
    
    return {
    "message": "Không tìm thấy khóa học"
    }
