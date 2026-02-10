# Schemas for creating new objects
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from pydantic import EmailStr, field_validator

from app.repository import SQLModelRepository
from app.models import User

class UserRepository(SQLModelRepository):
    model = User


class UserCreate(BaseModel): #???BaseModel
    name: str = Field(index=True) #index?
    email: EmailStr #from pydantic

    @field_validator('email') 
    @classmethod
    def normalize_email(cls, v):
        return v.lower()
    #password_hash: str

class UserUpdate(BaseModel):
    email: EmailStr | None = None

    @field_validator('email') 
    @classmethod
    def normalize_email(cls, v):
        return v.lower()

class UserRead(SQLModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime

class TaskCreate(SQLModel):
    category_id: int
    name: Optional[str]
    is_active: bool = False

class WheelCategoryCreate(SQLModel):
    name: str
    description: Optional[str]    

class ScoreCategoryCreate(SQLModel):
    category_id: int
    user_id: int = Field(foreign_key="user.id")
    score: int = Field(default=0)

