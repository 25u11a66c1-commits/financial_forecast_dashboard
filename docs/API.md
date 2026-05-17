# API Documentation

The OpenAPI schema is served at `/docs` and `/openapi.json` when the backend is running.

All endpoints except `/auth/login` require:

```http
Authorization: Bearer <token>
```

## Forecast Response Shape

```json
{
  "horizon": 90,
  "metrics": {"mae": 1200.4, "rmse": 1550.2, "mape": 4.7},
  "points": [
    {"date": "2026-01-01", "metric": "total_revenue", "actual": null, "forecast": 42000.0}
  ]
}
```
