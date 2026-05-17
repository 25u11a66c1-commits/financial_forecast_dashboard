import pandas as pd

from app.forecasting.engine import ForecastEngine


def test_naive_forecast_returns_requested_horizon():
    records = pd.DataFrame(
        {
            "date": pd.date_range("2025-01-01", periods=10),
            "category": ["Room Revenue"] * 10,
            "revenue": [1000 + i * 10 for i in range(10)],
            "expenses": [400] * 10,
            "room_revenue": [1000] * 10,
        }
    )
    result = ForecastEngine().forecast_metric(records, "revenue", 30)
    assert len(result.points) == 30
    assert result.points["yhat"].min() >= 0
