from app.db.session import AsyncSessionMaker
from sqlalchemy.ext.asyncio import AsyncSession

# Get DB session 
async def get_db() -> AsyncSession: # type: ignore
    async with AsyncSessionMaker() as session: #type: ignore
        try:
            yield session # type: ignore
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()    