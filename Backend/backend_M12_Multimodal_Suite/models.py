"""M12's contracts (spec section 5). Only the one the whole module's honesty rests on is written so far.

``SignalCard`` carries the validity protocol (spec 6.8). The rule is enforced in the type, not in a code review:
a card whose disposition is ``scored`` cannot be constructed unless every step of the protocol has passed. That is
FR-12.10 and acceptance gate AC-12.1.
"""
from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, model_validator

Disposition = Literal["scored", "coaching", "diagnostic", "suppressed"]

#: Spec 6.8, steps 1-3. A signal must clear all three to be scored.
MIN_TESTRETEST_R = 0.6
MIN_CONVERGENT_R = 0.4
MIN_INCREMENTAL_DR2 = 0.02


class FairnessReport(BaseModel):
    """Spec 6.8 step 4: subgroup analysis over gender, L1/accent group, device/camera quality and lighting."""

    groups_checked: list[str]
    significant_gap_after_correction: bool


class SignalCard(BaseModel):
    """One per feature. Lives in docs/signals/. The artefact that makes a signal defensible."""

    signal_id: str
    name: str
    operational_definition: str  # exact, measurable, no interpretation
    extraction_method: str
    unit: str
    reliability_testretest: float | None = None
    convergent_validity_r: float | None = None
    incremental_validity_dr2: float | None = None
    fairness_report: FairnessReport | None = None
    disposition: Disposition
    version: str
    reviewed_by: str
    reviewed_at: datetime

    @model_validator(mode="after")
    def _scored_needs_a_completed_validity_record(self) -> SignalCard:
        if self.disposition != "scored":
            return self
        failures = []
        if self.reliability_testretest is None or self.reliability_testretest < MIN_TESTRETEST_R:
            failures.append(f"test-retest r >= {MIN_TESTRETEST_R}")
        if self.convergent_validity_r is None or self.convergent_validity_r < MIN_CONVERGENT_R:
            failures.append(f"convergent validity r >= {MIN_CONVERGENT_R}")
        if self.incremental_validity_dr2 is None or self.incremental_validity_dr2 < MIN_INCREMENTAL_DR2:
            failures.append(f"incremental validity dR2 >= {MIN_INCREMENTAL_DR2}")
        if self.fairness_report is None or self.fairness_report.significant_gap_after_correction:
            failures.append("a fairness report with no significant subgroup gap")
        if not self.reviewed_by:
            failures.append("a reviewer")
        if failures:
            raise ValueError(f"signal {self.signal_id!r} cannot be 'scored' without: " + "; ".join(failures))
        return self
