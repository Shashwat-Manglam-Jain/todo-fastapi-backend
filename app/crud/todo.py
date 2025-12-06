from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Todo
from app.schemas import TodoCreate, TodoUpdate

async def create_todo(db: AsyncSession, todo_in: TodoCreate):
    todo = Todo(title=todo_in.title, description=todo_in.description)
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return todo

async def get_todos(db: AsyncSession):
    result = await db.execute(select(Todo))
    return result.scalars().all()

async def get_todo(db: AsyncSession, todo_id: int):
    result = await db.execute(select(Todo).where(Todo.id == todo_id))
    return result.scalars().first()

async def update(db: AsyncSession, todo_db: Todo, todo_in: TodoUpdate):
    if todo_in.title is not None:
        todo_db.title = todo_in.title
    if todo_in.description is not None:
        todo_db.description = todo_in.description
    if todo_in.completed is not None:
        todo_db.completed = todo_in.completed

    await db.commit()
    await db.refresh(todo_db)
    return todo_db

async def delete(db: AsyncSession, todo_db: Todo):
    await db.delete(todo_db)
    await db.commit()
