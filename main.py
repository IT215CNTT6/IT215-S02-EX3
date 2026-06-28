from fastapi import FastAPI 

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_students():
    active_std = []

    for std in students:
        if std["status"] == "active":
            active_std.append(std)
        
    if not active_std:
        return{
            "message": "Không có sinh viên đang học",
            "data": active_std
        }
    else:
        return{
           "students": active_std
        }

