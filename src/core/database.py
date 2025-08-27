from sqlalchemy.orm import DeclarativeBase, declared_attr
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs

from src.core.settings import settings

engine = create_async_engine(url=settings.DATABASE_URL, echo=True)

# set expire_on_commit=False so that there won't be implicit sync queries
# sent to the database after a commit
SessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)


# FastAPI dependency
async def get_db():
    async with SessionLocal() as session:
        yield session


class Base(DeclarativeBase, AsyncAttrs):
    @declared_attr.directive
    def __tablename__(cls):
        return cls.__name__.lower()
