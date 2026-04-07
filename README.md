# Physical Therapy Backend

FastAPI + MongoDB HTTP API for physical therapy management.

## Prerequisites

- Python 3.12+
- Docker & Docker Compose

## Quick Start

```bash
# 1. Start MongoDB
docker compose up -d

# 2. Create a virtual environment & install dependencies
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# 3. Copy env file and adjust secrets
cp .env.example .env

# 4. Seed the admin user
python -m scripts.seed_admin

# 5. Run the API
uvicorn app.main:app --reload --app-dir src

# 6. Open docs
open http://localhost:8000/docs
```

## Code Quality

```bash
# Install pre-commit hooks (one-time)
pre-commit install

# Manual lint & format
ruff check src/ scripts/ --fix
ruff format src/ scripts/
```

## Project Structure

```
pyproject.toml                 Project metadata & dependencies
docker-compose.yml             MongoDB + Mongo Express
openapi/openapi.json           API-first OpenAPI 3.1 spec
src/app/
├── main.py                    FastAPI app factory
├── dependencies.py            Reusable Depends (auth guards)
├── core/
│   ├── config.py              Pydantic Settings
│   ├── database.py            Motor + Beanie init
│   └── security.py            Password hashing & JWT helpers
├── models/
│   ├── user.py                User document
│   └── refresh_token.py       Refresh token document
├── schemas/
│   ├── auth.py                Login / refresh / token schemas
│   └── user.py                User read / create schemas
└── api/v1/
    ├── router.py              v1 aggregate router
    └── endpoints/
        └── auth.py            POST /login, POST /refresh
scripts/
└── seed_admin.py              Seed admin user into MongoDB
```

