"""MongoDB connection and Beanie ODM initialisation."""

from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient

from app.core.config import settings
from app.models.refresh_token import RefreshToken
from app.models.user import User

_client: AsyncIOMotorClient | None = None


async def init_db() -> None:
    """Create the Motor client and initialise Beanie with all document models."""
    global _client
    _client = AsyncIOMotorClient(settings.MONGO_URI)
    await init_beanie(
        database=_client[settings.DB_NAME],
        document_models=[User, RefreshToken],
    )


async def close_db() -> None:
    """Gracefully close the Motor client."""
    global _client
    if _client is not None:
        _client.close()
        _client = None
