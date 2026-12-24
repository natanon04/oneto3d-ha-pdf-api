from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from pdf_api.auth import require_pdf_render_secret
from pdf_api.config import get_settings
from pdf_api.gotenberg import gotenberg_ready, html_to_pdf


class HtmlToPdfRequest(BaseModel):
    html: str = Field(min_length=1, max_length=12_000_000)
    paper_width_mm: float = Field(ge=20, le=400)
    paper_height_mm: float = Field(ge=20, le=400)


def create_app() -> FastAPI:
    settings = get_settings()
    application = FastAPI(
        title="Oneto3D HA PDF API",
        description="Converts Oneto3D packing slips, shipping labels, and quotations from HTML to PDF.",
        docs_url="/docs" if settings.ha_enable_docs else None,
        redoc_url=None,
        openapi_url="/openapi.json" if settings.ha_enable_docs else None,
    )

    @application.get("/health", tags=["health"])
    async def health() -> dict:
        current = get_settings()
        engine = "mock" if current.ha_mode == "mock" else "gotenberg"
        ready = await gotenberg_ready(current)
        return {"status": "ok", "pdf": {"ready": ready, "engine": engine}}

    @application.post(
        "/v1/html-to-pdf",
        tags=["pdf"],
        response_class=Response,
        responses={200: {"content": {"application/pdf": {}}}},
    )
    async def create_html_pdf(
        body: HtmlToPdfRequest,
        _: None = Depends(require_pdf_render_secret),
    ) -> Response:
        try:
            pdf = await html_to_pdf(
                get_settings(),
                body.html,
                body.paper_width_mm,
                body.paper_height_mm,
            )
        except RuntimeError as error:
            raise HTTPException(status_code=502, detail=str(error)[:300]) from error
        return Response(content=pdf, media_type="application/pdf")

    return application


app = create_app()
