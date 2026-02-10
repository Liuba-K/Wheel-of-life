from fastapi import APIRouter, Depends
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.models import ScoreCategory

router = APIRouter()


@router.get("/")
async def list_score_categories(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(ScoreCategory))
    items = result.scalars().all()
    return items


@router.post("/")
async def create_score_category(
    score_category: ScoreCategory, session: AsyncSession = Depends(get_session)
):
    session.add(score_category)
    await session.commit()
    await session.refresh(score_category)
    return score_category

