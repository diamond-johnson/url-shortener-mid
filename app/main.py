from fastapi import FastAPI
from app.controllers import url_controller

app = FastAPI(
    title="URL Shortener Project",
    version="1.0.0",
    description="Midterm Project for Software Engineering Course"
)

app.include_router(url_controller.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to URL Shortener API"}