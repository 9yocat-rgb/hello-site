from fastapi import FastAPI

app = FastAPI()

@app.get("/api/hello")
def hello():
    return {"message": "Привет! Это бэкенд на FastAPI 🚀"}