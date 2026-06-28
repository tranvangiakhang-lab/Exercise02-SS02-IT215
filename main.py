from fastapi import FastAPI, HTTPException

app = FastAPI()


students = [
    {
        "id": 1,
        "name": "An",
        "age": 20
    },
    {
        "id": 2,
        "name": "Binh",
        "age": 21
    },
    {
        "id": 3,
        "name": "Cuong",
        "age": 22
    }
]


# Lấy toàn bộ danh sách sinh viên
@app.get("/students")
def get_students():
    return students


# Lấy sinh viên theo id
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )