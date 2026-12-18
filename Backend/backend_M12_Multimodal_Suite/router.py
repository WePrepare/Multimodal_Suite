"""M12 routes. Every route sits behind ``enforce_access`` on the ROUTER (access.py), so the sixteenth route cannot
forget it. The noun is ``multimodal`` (the registry slug in ai_core.modules_meta).

    GET  /v1/signals                         signal cards + dispositions (public: it holds no student's data)
    GET  /v1/candidates/{id}/baselines       personal baselines (the student only)

The rest of spec section 7 (audio, visual, calibrate, features, fused, clips) is registered when the feature behind
it exists. A route that answers 501 is a route somebody builds a screen for; one that does not exist is honest.
"""
from __future__ import annotations

from fastapi import APIRouter, Depends

from .access import enforce_access
from .models import SignalCard

router = APIRouter(prefix="/v1", dependencies=[Depends(enforce_access)])


@router.get("/signals", response_model=list[SignalCard], tags=["signals"])
def signals() -> list[SignalCard]:
    """Every signal M12 measures, with what is known about it. No card is written yet, so none is listed.

    Nothing here is ``scored``: a signal reaches that state only through a completed card (FR-12.10).
    """
    return []


@router.get("/candidates/{candidate_id}/baselines", tags=["baselines"])
def baselines(candidate_id: str) -> dict:
    """Personal baselines need at least three sessions (FR-12.13). None are measured yet, and that is said as such:
    ``not_measured`` is never rendered as a low score (AC-12.4)."""
    return {
        "candidate_id": candidate_id,
        "status": "not_measured",
        "reason": "Personal baselines need at least three sessions with measured delivery; none exist yet.",
        "baselines": {},
    }
