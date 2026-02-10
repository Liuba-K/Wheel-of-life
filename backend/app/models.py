from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from pydantic import EmailStr

class User(SQLModel, table=True):
    __tablename__ = "user"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    email: EmailStr = Field(index=True, unique=True) #EmailStr from pydantic
    #password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Task(SQLModel, table=True):
    __tablename__ = "task"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    category_id: int = Field(foreign_key="wheel_category.id")
    name: Optional[str]
    is_active: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    finished_at: datetime = Field(default=None)

class WheelCategory(SQLModel, table=True):
    __tablename__ = "wheel_category"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str]    

class ScoreCategory(SQLModel, table=True):
    __tablename__ = "score_category"
    id: Optional[int] = Field(default=None, primary_key=True)
    category_id: int = Field(foreign_key="wheel_category.id")
    user_id: int = Field(foreign_key="user.id")
    score: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
