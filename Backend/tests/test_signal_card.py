from datetime import datetime

import pytest
from pydantic import ValidationError

from backend_M12_Multimodal_Suite.models import FairnessReport, SignalCard

FAIR = FairnessReport(groups_checked=["gender", "l1", "device", "lighting"], significant_gap_after_correction=False)


def card(**kw):
    base = dict(
        signal_id="wpm", name="Words per minute", operational_definition="words / spoken seconds * 60",
        extraction_method="word timings", unit="wpm", disposition="coaching", version="1",
        reviewed_by="E1", reviewed_at=datetime(2026, 12, 18),
    )
    return SignalCard(**{**base, **kw})


def validated(**kw):
    return dict(reliability_testretest=0.7, convergent_validity_r=0.5, incremental_validity_dr2=0.03,
                fairness_report=FAIR, **kw)


@pytest.mark.gate
def test_ac_12_1_a_signal_with_no_validity_record_cannot_be_scored():
    with pytest.raises(ValidationError, match="cannot be 'scored'"):
        card(disposition="scored")


@pytest.mark.gate
def test_ac_12_1_a_fully_validated_signal_can_be_scored():
    assert card(disposition="scored", **validated()).disposition == "scored"


@pytest.mark.gate
@pytest.mark.parametrize("field,bad", [
    ("reliability_testretest", 0.59), ("convergent_validity_r", 0.39), ("incremental_validity_dr2", 0.019),
    ("reliability_testretest", None), ("fairness_report", None),
    ("fairness_report", FairnessReport(groups_checked=["l1"], significant_gap_after_correction=True)),
])
def test_ac_12_1_each_step_of_the_protocol_blocks_scoring(field, bad):
    with pytest.raises(ValidationError):
        card(disposition="scored", **{**validated(), field: bad})


@pytest.mark.parametrize("disposition", ["coaching", "diagnostic", "suppressed"])
def test_an_unvalidated_signal_is_still_a_valid_coaching_or_diagnostic_card(disposition):
    assert card(disposition=disposition).disposition == disposition
