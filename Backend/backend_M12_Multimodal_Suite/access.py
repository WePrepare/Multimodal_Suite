"""Who is asking — ``ai_core.guard``, declared once on the ROUTER so no route can be written without it.

A route names a student by path (``/candidates/{candidate_id}/...``), or names a record that belongs to one
(``/multimodal/{turn_id}/features``). The second kind is resolved to its owner here and ``may_see`` is asked, so
knowing an id is never enough. Routes that name nobody (``GET /v1/signals``) pass through by design: they hold no
student's data.
"""
from __future__ import annotations

from ai_core.guard import candidate_guard
from ai_core.identity import Principal
from fastapi import Depends, Request
from sqlmodel import Session, select

from .db import get_session
from .tables import M12Turn


def turn_owner(db: Session, turn_id: str, source_module: str | None = None) -> str | None:
    """The candidate a turn belongs to, or None when M12 has never heard of it (the handler then 404s)."""
    q = select(M12Turn).where(M12Turn.turn_id == turn_id)
    if source_module:
        q = q.where(M12Turn.source_module == source_module)
    rows = list(db.exec(q).all())
    return rows[0].candidate_id if rows else None


def enforce_access(request: Request, db: Session = Depends(get_session)) -> Principal | None:
    source = request.query_params.get("source_module")
    return candidate_guard({"turn_id": lambda t: turn_owner(db, t, source)})(request)


__all__ = ["enforce_access", "turn_owner"]
