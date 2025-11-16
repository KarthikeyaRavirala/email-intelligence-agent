from fastapi import FastAPI
from app.api.v1.api import api_router
from app.core.init_db import init_db

app = FastAPI(title="Email Intelligence Assistant API")

# Initialize database
init_db()

app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "Email Intelligence Assistant API running"}