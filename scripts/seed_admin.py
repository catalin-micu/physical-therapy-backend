"""Seed an admin user into MongoDB.

Usage:
    python -m scripts.seed_admin
"""

import asyncio

from app.core.config import settings
from app.core.database import close_db, init_db
from app.core.security import hash_password
from app.models.user import Role, User


async def seed() -> None:
    await init_db()

    existing = await User.find_one(User.email == settings.ADMIN_EMAIL)
    if existing is not None:
        print(f"Admin user already exists: {existing.email}")
    else:
        admin = User(
            email=settings.ADMIN_EMAIL,
            hashed_password=hash_password(settings.ADMIN_PASSWORD),
            role=Role.ADMIN,
        )
        await admin.insert()
        print(f"Admin user created: {admin.email}")

    await close_db()


if __name__ == "__main__":
    asyncio.run(seed())
