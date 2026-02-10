from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_session
from app.models import Task

router = APIRouter()

@router.get("/")
async def list_tasks(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Task))
    tasks = result.scalars().all()
    return tasks

@router.post("/")
async def create_task(task: Task, session: AsyncSession = Depends(get_session)):
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
