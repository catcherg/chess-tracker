"""Shared FastAPI dependency aliases.

Use these `Annotated` types in route signatures instead of repeating
`Depends(get_db)` everywhere. Later phases will add `CurrentUser`, etc.
"""

from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db

DbSession = Annotated[Session, Depends(get_db)]
