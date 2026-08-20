from app.database import async_session_maker
from sqlalchemy import select


class BaseDAO:
    model = None

    @classmethod
    async def find_all(cls):
        async with async_session_maker() as session:
            query = select(cls.model)
            bookings = await session.execute(query)
            return bookings.scalars().all()
        
    
    @classmethod
    async def find_with_filter(cls, filter:dict):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(**filter)
            stmt = await session.execute(query)
            return stmt.scalars().all()
        
    
    @classmethod
    async def find_by_id(cls, id: int):
        async with async_session_maker() as session:
            query = select(cls.model).where(cls.model.id==id)
            stmt = await session.execute(query)
            return stmt.scalar_one_or_none()