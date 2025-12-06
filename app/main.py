from fastapi import FastAPI
from app.database import engine, Base
from app.api.routes import todo


app = FastAPI(title="Async TODO App")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(todo.router, prefix="/todos", tags=["Todo"])
