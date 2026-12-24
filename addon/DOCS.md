# Oneto3D HA PDF API

เพิ่ม Git URL `https://github.com/natanon04/oneto3d-ha-pdf-api.git` ใน **Settings → Add-ons → Add-on Store → ⋮ → Repositories** แล้วติดตั้ง **Oneto3D HA PDF API** และ **Oneto3D Gotenberg**

กด **Install** แล้วเปิดแท็บ **Configuration** เพื่อใส่ `pdf_render_secret` เปิด Swagger และที่อยู่ Gotenberg หน้า Store ยังไม่มีฟอร์มนี้

กด **Update** เมื่อมีรุ่นใหม่ ห้าม Uninstall แล้วติดตั้งใหม่ ค่า `pdf_render_secret` จะอยู่ถ้าไม่เปลี่ยน slug `oneto3d_ha_pdf_api`

## Cloudflare Tunnel

ชี้ `ha-pdf-api.oneto3d.com` (หรือโดเมนที่ตั้ง) ไปพอร์ต **8020** เท่านั้น อย่าเปิดพอร์ต 3000 ของ Gotenberg ออกเน็ต

Swagger อยู่ที่ `/docs` เมื่อเปิด `ha_enable_docs`

## REST

| เส้น | คีย์ |
| --- | --- |
| `GET /health` | ไม่มี |
| `GET /docs` | ไม่มี (ถ้าเปิด docs) |
| `POST /v1/html-to-pdf` | `pdf_render_secret` |

บอดี้ JSON: `html`, `paper_width_mm`, `paper_height_mm` ได้ไฟล์ `application/pdf`

เว็บตั้ง `PDF_RENDER_URL=https://ha-pdf-api.oneto3d.com/v1/html-to-pdf` และ `PDF_RENDER_SECRET` ให้ตรงกับช่องใน add-on คนละค่ากับ `ha_api_key` ของ Tracking API
