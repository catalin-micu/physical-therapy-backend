"""Refresh-token document model (stored in MongoDB for rotation / revocation)."""

from datetime import datetime

from beanie import Document, Indexed
from pydantic import Field


class RefreshToken(Document):
    jti: Indexed(str, unique=True)  # type: ignore[valid-type]
    user_id: Indexed(str)  # type: ignore[valid-type]
    expires_at: datetime
    revoked: bool = Field(default=False)

    class Settings:
        name = "refresh_tokens"
