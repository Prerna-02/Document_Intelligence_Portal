from fastapi import FastAPI
from app.config import settings
from app.api import api_router

app = FastAPI(title=settings.app_name)
app.include_router(api_router)

@app.get("/")
def root():
    return {"app": settings.app_name, "env": settings.env}