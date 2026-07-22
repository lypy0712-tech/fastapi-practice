from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DB_HOST = "81.17.83.242"
DB_PORT = "15432"
DB_USER = "postgres"
DB_PASS = "admin"
DB_NAME = "postges"

DATABASE_URL = "postgresql+asyncpg://postgres:admin@81.17.83.242:15432/postgres"

# DATABASE_URL = f"postgresql:asyncpg://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_async_engine(DATABASE_URL)
async_session_maker = sessionmaker(engine, class_ = AsyncSession, expire_on_commit= False)

class Base(DeclarativeBase):
    pass

