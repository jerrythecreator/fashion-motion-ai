from fastapi import FastAPI
from app.api.v1.endpoints import generate

app = FastAPI(title="Fashion Motion AI API")

app.include_router(generate.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"status": "Fashion Motion AI is running"}
