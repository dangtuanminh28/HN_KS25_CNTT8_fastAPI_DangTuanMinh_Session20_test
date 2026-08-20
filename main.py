from fastapi import FastAPI
from routers import router_students
app = FastAPI()
app.include_router(router_students)
@app.get("/")
def home() :
    return {
        "message": "Api đang chạy"
    }