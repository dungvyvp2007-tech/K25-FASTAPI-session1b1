"""
Luồng xử lý khi gọi /getStudents
Người dùng hoặc Frontend gửi một HTTP Request với phương thức GET đến endpoint /getStudents.

FastAPI tiếp nhận request, định tuyến (route) đến hàm xử lý get_students().

Bên trong hàm, danh sách sinh viên (mảng students) được ép kiểu sang chuỗi bằng hàm str(students), kết quả trả về là một chuỗi dạng: "Danh sach sinh vien: ['An', 'Binh', 'Cuong']".

FastAPI đóng gói chuỗi này vào HTTP Response Body và gửi về Frontend.
"""
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return {
        "students": students
    }