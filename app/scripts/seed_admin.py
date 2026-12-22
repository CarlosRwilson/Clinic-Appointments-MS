import asyncio
from sqlmodel import select
from app.core.config import settings
#Import all models so SQLModel can see them
from app.models.user import User, UserRole

from app.core.auth import hash_password
from app.api.dependencies import AsyncSessionMaker

if not settings.admin_email or not settings.admin_password:
    raise RuntimeError("Set ADMIN_EMAIL and ADMIN_PASSWORD in .env before seeding")
email = settings.admin_email.strip().lower()
password = settings.admin_password.get_secret_value()
async def seed_complete_data() -> None:
    # Alembic manages the tables now so no need of the create_db_and_tables()

    async with AsyncSessionMaker() as db: #type: ignore
        # Use .execute() for Async compatibility
        result = await db.execute(select(User).where(User.email == email))
        admin = result.scalars().first()

        if admin:
            print("ℹ️ Admin already exists:", admin.email)
            return

        admin = User(
            display_id=10,
            full_name="Admin User", # [cite: 256]
            email=email, # [cite: 269]
            phone_number="+1-555-0301", # [cite: 269]
            hashed_password=hash_password(password),
            role=UserRole.ADMIN, # [cite: 269]
            is_active=True
        )

        db.add(admin)
        await db.commit()
        await db.refresh(admin)
        print("✅ Admin created successfully")

if __name__ == "__main__":
    import sys
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(seed_complete_data())