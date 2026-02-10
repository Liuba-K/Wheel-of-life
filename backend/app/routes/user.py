from fastapi import APIRouter, Depends
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_session
from app.models import User
from app.routes.structures import UserCreate, UserUpdate

from app.routes.structures import UserRepository 
from app.services import UserService
router = APIRouter()

@router.get("/")
async def list_users(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(User))
    users = result.scalars().all()
    return users

@router.get("/{user_id}")
async def get_user(user_id: int, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(User).where(User.id == user_id))
    user = UserRepository(session)
    """
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    """
    return await user.get_by_id(user_id)
#!!!!
@router.post("/")
async def create_user(
    user: User
    #user_service: Annotated[UserService, Depends(UserService)] = Depends(UserRepository)
    ):
    user_id = await UserService(UserRepository()).create_user(user)
    return {"user_id": user_id}

@router.put("/{user_id}")
async def update_user(user_id: int, user: UserUpdate, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.email = user.email
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user

@router.delete("/{user_id}")
async def delete_user(user_id: int, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    await session.delete(user)
    await session.commit()
    return {"message": "User deleted successfully"}
