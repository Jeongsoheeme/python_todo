from fastapi import FastAPI
from app.routers import todos
from contextlib import asynccontextmanager
from app.init_db import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="Python Todo API",
    description="Python Todo API",
    version="0.1.0",
    docs_url="/docs",
    lifespan=lifespan
)

app.include_router(todos.router)

@app.get("/")
def root():
    return {
        "message": "TODO API에 오신 것을 환영합니다!",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
