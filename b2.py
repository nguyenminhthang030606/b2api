# endpoint hiện tại là get /student
# khi gọi GET /students lại bị lỗi 404 Not Found vì trong code là student mà ng dùng lại gọi students
# student không phù hợp với yêu cầu danh sách sinh viên vì /student là lấy sinh viên còn students ms là nhiều sinh viên phù hợp hơn để lấy danh sách
# return students[0] chưa đúng với yêu cầu nghiệp vụ vì bài yêu cầu lấy toàn bộ danh sách sinh viên
# api đúng theo yêu cầu có đường dẫn là get /students
# sửa lại như sau
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students