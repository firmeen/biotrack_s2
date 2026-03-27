# Biotrack S2

Production-style health-tech monitoring dashboard scaffold with modular Flask backend and static frontend pages.

## Current baseline
- Frontend pages: `dashboard.html`, `history.html`, `events.html`, `about.html`
- Shared assets: `assets/css/style.css`, `assets/js/*.js`
- Backend: Flask app factory under `backend/app`
- API endpoints:
  - `GET /api/health`
  - `GET /api/latest`
  - `GET /api/history?date=YYYY-MM-DD`
  - `GET /api/events?date=YYYY-MM-DD`
  - `GET /api/summary?date=YYYY-MM-DD`
  - `GET /api/chart?date=YYYY-MM-DD`

## Run backend locally
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```

## Notes
- Default mode is `mock` for development.
- MySQL repository wiring is intentionally isolated in repository layer for future extension.
