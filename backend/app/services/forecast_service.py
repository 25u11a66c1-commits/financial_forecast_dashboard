import pandas as pd
from fastapi import HTTPException
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.forecasting.engine import ForecastEngine
from app.models import FinancialRecord, Forecast, ForecastCategory
from app.schemas.common import CategoryForecastPoint, ForecastPoint, ForecastResponse, Metrics


class ForecastService:
    def __init__(self, db: Session):
        self.db = db
        self.engine = ForecastEngine()

    def _records_df(self) -> pd.DataFrame:
        rows = self.db.execute(select(FinancialRecord)).scalars().all()
        if not rows:
            raise HTTPException(
                status_code=404, detail="No financial records available. Upload data first."
            )
        return pd.DataFrame(
            [
                {
                    "date": row.date,
                    "category": row.category,
                    "revenue": row.revenue,
                    "expenses": row.expenses,
                    "room_revenue": row.room_revenue,
                }
                for row in rows
            ]
        )

    def forecast(self, horizon: int) -> ForecastResponse:
        cached = (
            self.db.execute(
                select(Forecast).where(
                    Forecast.horizon == horizon, Forecast.metric == "total_revenue"
                )
            )
            .scalars()
            .all()
        )
        if cached:
            first = cached[0]
            return ForecastResponse(
                horizon=horizon,
                metrics=Metrics(mae=first.mae, rmse=first.rmse, mape=first.mape),
                points=[
                    ForecastPoint(
                        date=row.forecast_date,
                        metric=row.metric,
                        actual=row.actual,
                        forecast=row.yhat,
                        lower=row.yhat_lower,
                        upper=row.yhat_upper,
                    )
                    for row in cached
                ],
            )

        records = self._records_df()
        result = self.engine.forecast_metric(records, "revenue", horizon)
        self.db.execute(
            delete(Forecast).where(Forecast.horizon == horizon, Forecast.metric == "total_revenue")
        )
        objects = [
            Forecast(
                metric="total_revenue",
                horizon=horizon,
                forecast_date=row.ds.date(),
                actual=None,
                yhat=float(row.yhat),
                yhat_lower=float(row.yhat_lower),
                yhat_upper=float(row.yhat_upper),
                mae=result.metrics["mae"],
                rmse=result.metrics["rmse"],
                mape=result.metrics["mape"],
            )
            for row in result.points.itertuples(index=False)
        ]
        self.db.bulk_save_objects(objects)
        self.db.commit()
        return self.forecast(horizon)

    def category_forecast(self, horizon: int) -> list[CategoryForecastPoint]:
        cached = (
            self.db.execute(select(ForecastCategory).where(ForecastCategory.horizon == horizon))
            .scalars()
            .all()
        )
        if cached:
            return [
                CategoryForecastPoint(
                    date=row.forecast_date,
                    category=row.category,
                    actual=row.actual,
                    forecast=row.yhat,
                    confidence=row.confidence,
                )
                for row in cached
            ]
        records = self._records_df()
        forecasts = self.engine.forecast_categories(records, horizon)
        self.db.execute(delete(ForecastCategory).where(ForecastCategory.horizon == horizon))
        self.db.bulk_save_objects(
            [
                ForecastCategory(
                    category=row.category,
                    horizon=horizon,
                    forecast_date=row.date,
                    actual=None,
                    yhat=float(row.forecast),
                    confidence=float(row.confidence),
                )
                for row in forecasts.itertuples(index=False)
            ]
        )
        self.db.commit()
        return self.category_forecast(horizon)
