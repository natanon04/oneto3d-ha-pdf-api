import json
import os
from pathlib import Path

options = json.loads(Path("/data/options.json").read_text())
os.environ["PDF_RENDER_SECRET"] = str(options.get("pdf_render_secret", ""))
os.environ["GOTENBERG_URL"] = str(options.get("gotenberg_url") or "http://127.0.0.1:3000")
os.environ["HA_MODE"] = str(options.get("ha_mode") or "live")
docs = options.get("ha_enable_docs", True)
os.environ["HA_ENABLE_DOCS"] = "true" if docs in (True, "true", "True", 1, "1") else "false"
os.execvp("uvicorn", ["uvicorn", "pdf_api.main:app", "--host", "0.0.0.0", "--port", "8020"])
