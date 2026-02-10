from abc import ABC, abstractmethod
from app.db import async_session
from sqlmodel import select, insert

class AbstractRepository(ABC):

    @abstractmethod
    async def find_all():
        raise NotImplementedError

  
    @abstractmethod
    async def add():
        raise NotImplementedError


    @abstractmethod
    async def get_by_id():
        raise NotImplementedError


    @abstractmethod
    async def update():
        raise NotImplementedError

    @abstractmethod
    async def delete():
        raise NotImplementedError

class SQLModelRepository(AbstractRepository):
    model = None

    async def find_all(self): #filter_by=None
        async with async_session() as session:
            stmt = select(self.model)
            result = await session.execute(stmt)
            result = [row[0].to_read_model() for row in result.all()]
            return result

    async def add(self, data: dict):
        async with async_session() as session:
            stmt = insert(self.model).values(**data).returning(self.model.id)
            result = await session.execute(stmt)
            await session.commit(stmt)
            return result.scalar_one()
"""
    @abstractmethod
    async def create(self, task: Task) -> Task: ...

    @abstractmethod
    async def update(self, task: Task) -> Task: ...

    @abstractmethod
    async def delete(self, task: Task) -> None: ...
"""


