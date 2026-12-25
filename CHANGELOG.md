# Changelog

## 8.0.3

- Gotenberg `--log-level` stays lowercase (`info` not `INFO`); ignore unreadable options instead of crashing

## 8.0.2 / 0.1.2

- Gotenberg start script reads `/data/options.json` as root then drops to `gotenberg` (fixes `jq: Permission denied`)

## 0.1.1

- Configuration UI for both add-ons (PDF API secret/docs URL, Gotenberg log level and timeout)
- Thai and English field labels

## 0.1.0

- FastAPI `POST /v1/html-to-pdf` with `pdf_render_secret`
- Swagger at `/docs`
- Companion Gotenberg add-on on localhost:3000
- Host port 8020 so it does not collide with Tracking API on 8010
