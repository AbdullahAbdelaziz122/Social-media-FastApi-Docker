import uuid
from collections.abc import AsyncGenerator
from datetime import datetime, UTC

from sqlalchemy import String, Text, Uuid
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

DATABASE_URL = "sqlite+aiosqlite:///./test.db"

class Base(DeclarativeBase):
    pass

class Post(Base):
    __tablename__ = "posts"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    

    caption: Mapped[str | None] = mapped_column(Text)
    
    url: Mapped[str] = mapped_column(String)
    file_type: Mapped[str] = mapped_column(String)
    file_name: Mapped[str] = mapped_column(String)
    

    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(UTC))

engine = create_async_engine(DATABASE_URL)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

async def create_db_and_tables():

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session