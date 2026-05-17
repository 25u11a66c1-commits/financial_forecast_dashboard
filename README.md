# AI Financial Forecasting Dashboard

Production-ready MVP for hospitality finance forecasting. Upload historical CSV/XLSX data, generate revenue and expense forecasts, view interactive SaaS-style dashboards, get AI business explanations, and export PDF/Excel reports.

## Quick Start

```bash
cp .env.example .env
docker compose up --build
```

Open:

- Frontend: http://localhost:5173
- API docs: http://localhost:8000/docs
- Demo login: `demo@hotel.ai` / `demo123`

## Upload Schema

CSV/XLSX files should include:

| column | example |
| --- | --- |
| `date` | `2025-01-01` |
| `category` | `Room Revenue` |
| `revenue` | `42800` |
| `expenses` | `19600` |
| `room_revenue` | `35100` |

Optional columns: `property`, `notes`.

## Architecture

```mermaid
flowchart LR
  UI[React + Vite Dashboard] --> API[FastAPI API v1]
  API --> Auth[JWT Demo Auth]
  API --> Upload[Preprocessing Pipeline]
  Upload --> DB[(PostgreSQL)]
  API --> Forecast[Prophet + XGBoost Forecasting]
  Forecast --> Store[Forecast Tables]
  API --> AI[OpenAI Insights + Rule Fallback]
  API --> Export[PDF + Excel Reports]
  Store --> DB
  AI --> DB
  Export --> DB
```

## API

- `POST /api/v1/auth/login`
- `POST /api/v1/upload`
- `GET /api/v1/forecast?horizon=90`
- `GET /api/v1/forecast/category?horizon=90`
- `GET /api/v1/dashboard/summary?horizon=90`
- `GET /api/v1/insights?horizon=90`
- `GET /api/v1/reports/pdf?horizon=90`
- `GET /api/v1/reports/excel?horizon=90`

## Development

Backend:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
pytest
```

Frontend:

```bash
cd frontend
npm install
npm run lint
npm run test
```

## Sample Data

`sample_data/hotel_finance_sample.csv` is loaded on first Docker startup. It contains realistic daily hotel revenue, room revenue, expenses, and category records.

## Screenshots

Place demo screenshots in `docs/screenshots/`:

- `dashboard-light.png`
- `dashboard-dark.png`
- `upload-flow.png`
- `report-preview.png`
