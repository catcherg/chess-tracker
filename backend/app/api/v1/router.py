"""Aggregator for all v1 routers.

As later phases add routers (auth, accounts, games, badges, progression,
billing, webhooks, sync), include them here with appropriate prefixes and tags.
"""

from fastapi import APIRouter

api_router = APIRouter()


@api_router.get("/ping", tags=["meta"])
def ping() -> dict[str, str]:
    """Sanity-check endpoint. Confirms the v1 router is mounted."""
    return {"message": "pong"}
