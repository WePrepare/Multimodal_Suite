"""Where M12 keeps things. Every path and port can be overridden from the environment; nothing here is a secret."""
import os
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
ROOT = BACKEND.parent

#: PORTS.txt: M12 is API 8112, web 5212. Formula 8100+n / 5200+n; never hard-coded elsewhere.
PORT = int(os.getenv("BACKEND_PORT", "8112"))
DATABASE_URL = os.getenv("M12_DATABASE_URL", f"sqlite:///{(BACKEND / 'dev.db').as_posix()}")
MODULE_JSON = ROOT / "module.json"
ORIGINS = ["http://localhost:5212", "http://127.0.0.1:5212", "http://localhost:5173"]
