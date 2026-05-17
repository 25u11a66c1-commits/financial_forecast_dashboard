from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UploadResponse(BaseModel):
    dataset_id: int
    row_count: int
    validation_report: dict


class ForecastPoint(BaseModel):
    date: date
    metric: str
    actual: float | None = None
    forecast: float
    lower: float
    upper: float


class Metrics(BaseModel):
    mae: float
    rmse: float
    mape: float


class ForecastResponse(BaseModel):
    horizon: int
    metrics: Metrics
    points: list[ForecastPoint]


class CategoryForecastPoint(BaseModel):
    date: date
    category: str
    actual: float | None = None
    forecast: float
    confidence: float


class DashboardSummary(BaseModel):
    total_revenue: float
    forecast_growth_pct: float
    expense_trend_pct: float
    best_performing_category: str
    historical: list[dict]
    category_comparison: list[dict]
    revenue_breakdown: list[dict]
    monthly_trends: list[dict]


class InsightOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    body: str
    severity: str
    source: str
    created_at: datetime
