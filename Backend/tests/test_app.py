import json

import pytest
from ai_core.testing import assert_refuses_strangers
from fastapi.testclient import TestClient

from backend_M12_Multimodal_Suite import config
from backend_M12_Multimodal_Suite.app import app

RIYA, ASHA = "riya-0001", "asha-0002"


def student(cid):
    return {"X-Role": "student", "X-Candidate-Id": cid}


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:      # runs the lifespan (db.init)
        yield c


def test_health_and_status(client):
    got = client.get("/health").json()
    assert got == {"status": "ok", "module": "M12"}
    assert client.get("/status").status_code == 200


@pytest.mark.gate
def test_every_candidate_route_refuses_strangers(client):
    checked = assert_refuses_strangers(client, app)
    assert ("GET", "/v1/candidates/{candidate_id}/baselines") in checked


def test_a_student_reads_their_own_baselines_and_it_says_not_measured(client):
    got = client.get(f"/v1/candidates/{RIYA}/baselines", headers=student(RIYA)).json()
    assert got["status"] == "not_measured" and got["baselines"] == {}      # missing is never a low score


def test_one_student_cannot_read_another(client):
    assert client.get(f"/v1/candidates/{ASHA}/baselines", headers=student(RIYA)).status_code == 403


def test_signals_are_public_and_none_is_scored_yet(client):
    got = client.get("/v1/signals")
    assert got.status_code == 200 and got.json() == []


def test_the_guard_is_on_the_router_not_on_each_route():
    """Rule 1 of the TODO: no route can be written without identity. Every /v1 route carries the dependency."""
    from backend_M12_Multimodal_Suite.access import enforce_access
    from backend_M12_Multimodal_Suite.router import router

    assert router.routes and all(
        any(d.call is enforce_access for d in r.dependant.dependencies) for r in router.routes
    )


def test_module_json_matches_the_ports_and_declares_every_upstream_optional():
    manifest = json.loads(config.MODULE_JSON.read_text(encoding="utf-8"))
    assert manifest["module"] == "M12" and manifest["ports"] == {"backend": 8112, "frontend": 5212}
    assert config.PORT == 8100 + 12
    assert manifest["depends_on"] and all(not d["required"] and d["on_missing"] for d in manifest["depends_on"])
