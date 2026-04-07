"""User document model."""

from datetime import UTC, datetime
from enum import StrEnum

from beanie import Document, Indexed
from pydantic import EmailStr, Field


class Role(StrEnum):
    ADMIN = "admin"
    USER = "user"


class User(Document):
    email: Indexed(EmailStr, unique=True)  # type: ignore[valid-type]
    hashed_password: str
    role: Role = Role.USER
    is_active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    class Settings:
        name = "users"
