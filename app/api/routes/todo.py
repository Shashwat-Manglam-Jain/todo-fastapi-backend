from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas import TodoCreate, TodoRead, TodoUpdate
from app.crud import todo as crud
from app.api.deps import get_db

router = APIRouter() 

@router.post("/", response_model=TodoRead)
async def create(todo_in: TodoCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_todo(db, todo_in)

@router.get("/", response_model=list[TodoRead])
async def list_all(db: AsyncSession = Depends(get_db)):
    return await crud.get_todos(db)

@router.get("/{todo_id}", response_model=TodoRead)
async def get(todo_id: int, db: AsyncSession = Depends(get_db)):
    todo = await crud.get_todo(db, todo_id)
    if not todo:
        raise HTTPException(404, "Todo not found")
    return todo

@router.put("/{todo_id}", response_model=TodoRead)
async def update(todo_id: int, todo_in: TodoUpdate, db: AsyncSession = Depends(get_db)):
    todo = await crud.get_todo(db, todo_id)
    if not todo:
        raise HTTPException(404, "Todo not found")
    return await crud.update(db, todo, todo_in)  

@router.delete("/{todo_id}")
async def delete(todo_id: int, db: AsyncSession = Depends(get_db)):
    todo = await crud.get_todo(db, todo_id)
    if not todo:
        raise HTTPException(404, "Todo not found")
    await crud.delete(db, todo)
    return {"status": "deleted"}
