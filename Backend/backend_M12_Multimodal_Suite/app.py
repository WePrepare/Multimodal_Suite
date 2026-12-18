"""M12 — Multimodal Analysis Suite, on its reserved port 8112 (PORTS.txt).

    .venv/Scripts/python -m uvicorn backend_M12_Multimodal_Suite.app:app --port 8112
"""
from __future__ import annotations

from contextlib import asynccontextmanager

from ai_core.modules_meta import ModuleStatus, module_status
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import config, db
from .router import router

MODULE_ID = "M12"


@asynccontextmanager
async def lifespan(_app: FastAPI):
    db.init()
    yield


app = FastAPI(title="M12 — Multimodal Analysis Suite", version="0.1.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=config.ORIGINS, allow_methods=["*"], allow_headers=["*"])
app.include_router(router)


@app.get("/health", tags=["meta"])
def health() -> dict:
    return {"status": "ok", "module": MODULE_ID}


@app.get("/status", response_model=ModuleStatus, tags=["meta"])
def status() -> ModuleStatus:
    return module_status(MODULE_ID)
