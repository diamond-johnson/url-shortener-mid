from fastapi import FastAPI

app = FastAPI(
    title="URL Shortener Project",
    version="1.0.0"
)

@app.get("/")
def health_check():
    return {"status": "running"}