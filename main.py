from fastapi import FastAPI
from routers import router

app = FastAPI(title="Employee Management API")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Welcome to PostgreSQL API"}

