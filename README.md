# M12 — Multimodal Analysis Suite

Measures how an answer was said and worded (pace, pauses, fillers, structure, and optional camera presence), and
never infers emotion, personality, honesty or hireability. Spec and running task list: `plan_in_depth/` (kept on the
`todo` branch). Port: API 8112, web 5212 (`PORTS.txt`).

**State:** scaffold only. Identity is enforced on the router, `SignalCard` refuses `scored` without a completed
validity record, and `GET /v1/signals` and `GET /v1/candidates/{id}/baselines` answer honestly that nothing is
measured yet. No extractor exists.

```powershell
cd Backend
python -m venv .venv
.venv\Scripts\pip install -e ".[dev]"
.venv\Scripts\python -m pytest -q
.venv\Scripts\python -m uvicorn backend_M12_Multimodal_Suite.app:app --port 8112
```
