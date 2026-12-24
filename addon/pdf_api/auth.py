from fastapi import Header, HTTPException

from pdf_api.config import get_settings


def require_pdf_render_secret(authorization: str | None = Header(default=None)) -> None:
    settings = get_settings()
    if not settings.pdf_render_secret:
        raise HTTPException(status_code=503, detail="PDF render secret is not configured")
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="missing API key")
    token = authorization[7:].strip()
    if token != settings.pdf_render_secret:
        raise HTTPException(status_code=401, detail="invalid API key")
