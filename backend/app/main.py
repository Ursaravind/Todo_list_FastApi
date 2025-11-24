from fastapi import FastAPI

from . import models
from .database import engine
from .routers import todos

models.Base.metadata.create_all(bind=engine)
app  = FastAPI(title="Todo API",version="1.0.0")

app.include_router(todos.router)

@app.get("/")
def root():
    return {"msg":"todo running"}