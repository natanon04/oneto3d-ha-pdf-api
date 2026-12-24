# Oneto3D HA PDF API

Home-side FastAPI that turns Oneto3D packing slips, shipping labels, and quotations into PDFs. Chromium stays on the LAN; only this API is on Cloudflare.

Git: [https://github.com/natanon04/oneto3d-ha-pdf-api.git](https://github.com/natanon04/oneto3d-ha-pdf-api.git)

## สัญญา

- `GET /health` — รวม `pdf.ready`
- `GET /docs` — Swagger เมื่อ `HA_ENABLE_DOCS=true`
- `POST /v1/html-to-pdf` — Bearer `PDF_RENDER_SECRET`

Cloudflare Tunnel ชี้พอร์ต **8020** เท่านั้น อย่าเปิดพอร์ต 3000 ของ Gotenberg ออกเน็ต

## รันตอนพัฒนา

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
HA_MODE=mock PDF_RENDER_SECRET=dev-key HA_ENABLE_DOCS=true .venv/bin/uvicorn pdf_api.main:app --port 8020
.venv/bin/pytest -q
```

## ติดตั้งบน HAOS

1. Settings → Add-ons → Add-on Store → เมนู ⋮ → Repositories
2. วาง `https://github.com/natanon04/oneto3d-ha-pdf-api.git`
3. ติดตั้ง **Oneto3D Gotenberg** แล้วติดตั้ง **Oneto3D HA PDF API**
4. ตั้ง `pdf_render_secret` ให้ตรงกับ Plesk `PDF_RENDER_SECRET`
5. Tunnel ไป `:8020`

กด **Update** เมื่อมีรุ่นใหม่ ห้ามถอนแล้วติดตั้งใหม่
