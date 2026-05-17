# Architecture

The app uses a conventional full-stack layout:

- React dashboard handles authentication, upload, filtering, charts, and report downloads.
- FastAPI exposes versioned REST endpoints and owns validation, forecasting orchestration, insights, and exports.
- PostgreSQL stores uploaded datasets, cleaned financial records, forecast points, category forecasts, AI insights, and export metadata.
- Prophet models daily revenue-like time series. XGBoost models category-level forecasts using date features and category encoding.
- OpenAI is optional. If no API key is configured or the request fails, deterministic business-rule explanations are returned.

```mermaid
sequenceDiagram
  participant U as User
  participant F as React
  participant A as FastAPI
  participant P as Preprocessor
  participant M as Forecast Engine
  participant D as PostgreSQL
  participant I as Insights
  U->>F: Upload CSV/XLSX
  F->>A: POST /upload
  A->>P: Validate and clean
  P->>D: Store dataset + records
  F->>A: GET /forecast
  A->>M: Train/predict
  M->>D: Store forecast points
  F->>A: GET /insights
  A->>I: Generate explanation
  I->>D: Store insight
```
