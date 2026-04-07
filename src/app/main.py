"""FastAPI application factory."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import router as v1_router
from app.core.database import close_db, init_db


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Startup / shutdown lifecycle hook."""
    await init_db()
    yield
    await close_db()


app = FastAPI(
    title="Physical Therapy API",
    version="0.1.0",
    description="HTTP API for physical therapy management",
    lifespan=lifespan,
)

app.include_router(v1_router)
