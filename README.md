# Chess Tracker

A gamified chess progression tracker. Pulls game data from Chess.com and Lichess, normalizes ratings into percentile-based internal ranks (Bronze → Champion), awards badges based on PGN analysis, and offers a premium tier via Stripe.

> **Status:** Phase 1 — Environment, repo, and tooling. This scaffold boots a FastAPI backend, a Next.js frontend, and a Postgres database via Docker Compose. CI runs lint + tests on every PR. Database models, integrations, and feature work land in subsequent phases.

## Repository layout

```
chess-tracker/
├── backend/        FastAPI + SQLAlchemy + Alembic
├── frontend/       Next.js 15 + React 19 + Tailwind
├── infra/          Docker Compose for local dev
├── .github/        CI workflows
└── README.md
```

## Prerequisites

Install once on your machine:

| Tool                   | Version | Why                                  |
| ---------------------- | ------- | ------------------------------------ |
| **Docker Desktop**     | latest  | Runs Postgres + backend locally      |
| **Node.js**            | ≥ 20    | Frontend tooling and Vercel parity   |
| **Python**             | ≥ 3.11  | Optional — for running tests in IDE  |
| **uv** (Python pkg mgr)| latest  | Fast pip replacement; optional       |
| **Git**                | any     | Version control                      |

Install uv (one-liner):
- macOS / Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Windows (PowerShell): `irm https://astral.sh/uv/install.ps1 | iex`

## First-time setup

### 1. Get the code into version control

```bash
cd path/to/chess-tracker
git init
git add .
git commit -m "Phase 1: scaffold"
```

Then create an empty repo on GitHub and push:

```bash
git remote add origin git@github.com:YOUR_USERNAME/chess-tracker.git
git branch -M main
git push -u origin main
```

### 2. Backend — install Python deps locally (optional but recommended)

You don't strictly need this — the Docker container has its own deps — but installing locally lets your IDE (VS Code, PyCharm) provide autocomplete and lint feedback.

```bash
cd backend
uv venv
# macOS / Linux:
source .venv/bin/activate
# Windows (PowerShell):
# .venv\Scripts\Activate.ps1

uv pip install -e ".[dev]"
```

### 3. Frontend — install Node deps

```bash
cd ../frontend
npm install
```

This generates `package-lock.json`, which **must be committed**. Once committed, CI can use `npm ci` for reproducible installs.

```bash
cd ..
git add frontend/package-lock.json
git commit -m "Add frontend lockfile"
```

### 4. Configure environment variables

```bash
# Backend
cp backend/.env.example backend/.env

# Frontend
cp frontend/.env.example frontend/.env.local
```

The defaults work for local Docker dev. You'll add real secrets (Stripe keys, Lichess client ID, etc.) in later phases.

## Running locally

### Start the backend + database

```bash
cd infra
docker compose up --build
```

This boots:
- **Postgres** on `localhost:5432` (user `chess`, password `chess`, db `chess_tracker`)
- **FastAPI** on `localhost:8000` with hot reload

To run in the background:

```bash
docker compose up -d --build
docker compose logs -f backend  # tail backend logs
```

To stop:

```bash
docker compose down               # stop, keep data
docker compose down -v            # stop and wipe Postgres volume
```

### Start the frontend

In a second terminal:

```bash
cd frontend
npm run dev
```

The frontend runs on `localhost:3000` and calls the backend at `localhost:8000`.

## Verifying Phase 1 works

After `docker compose up` and `npm run dev`, all of these should succeed:

```bash
# Backend liveness
curl http://localhost:8000/health
# → {"status":"ok"}

# v1 router mounted
curl http://localhost:8000/api/v1/ping
# → {"message":"pong"}

# OpenAPI schema (visit in browser for interactive docs)
open http://localhost:8000/docs
```

Open `http://localhost:3000` in your browser. You should see the "Chess Tracker — Phase 1 — Scaffold is alive" page.

## Tests and linting

### Backend

```bash
cd backend

# Lint
ruff check .

# Auto-fix lint
ruff check --fix .

# Tests
pytest
```

You can also run tests inside the Docker container:

```bash
docker compose exec backend pytest
```

### Frontend

```bash
cd frontend

npm run lint
npm run typecheck
npm run format        # auto-format
npm run build         # production build
```

## Database migrations (Alembic)

Phase 1 doesn't ship any migrations yet — Phase 2 adds the first one. The plumbing is in place. Once you have models, generate a migration with:

```bash
# From backend/ with the venv active and Postgres running
alembic revision --autogenerate -m "initial schema"
alembic upgrade head
```

Inside Docker:

```bash
docker compose exec backend alembic revision --autogenerate -m "initial schema"
docker compose exec backend alembic upgrade head
```

## Architecture cheat sheet

| Layer                    | Lives in                                  | Talks to                |
| ------------------------ | ----------------------------------------- | ----------------------- |
| API routes (thin)        | `backend/app/api/v1/`                     | services                |
| Business logic           | `backend/app/services/` *(Phase 3+)*      | repositories, integrations |
| DB access                | `backend/app/repositories/` *(Phase 2+)*  | SQLAlchemy `Session`    |
| External integrations    | `backend/app/services/{lichess,chesscom,stripe}_service.py` | HTTP APIs |
| Background jobs          | `backend/app/jobs/` *(Phase 3+)*          | services                |
| ORM models               | `backend/app/models/` *(Phase 2+)*        | DB                      |
| Pydantic schemas         | `backend/app/schemas/` *(Phase 2+)*       | API I/O                 |

The rule: API routes never touch the DB directly, services never construct SQL by hand, and repositories never know about HTTP. This makes everything testable in isolation.

## What's next

Phase 2: database models for `users`, `linked_accounts`, `games`, `xp_events`, `badges`, `user_badges`, `rank_snapshots`, `subscriptions`, and `stripe_events`, plus the initial Alembic migration.

## License

MIT — see [LICENSE](./LICENSE).
