from fastapi import APIRouter, Depends
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.models import WheelCategory

router = APIRouter()


@router.get("/")
async def list_wheel_categories(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(WheelCategory))
    categories = result.scalars().all()
    return categories


@router.post("/")
async def create_wheel_category(
    category: WheelCategory, session: AsyncSession = Depends(get_session)
):
    session.add(category)
    await session.commit()
    await session.refresh(category)
    return category

