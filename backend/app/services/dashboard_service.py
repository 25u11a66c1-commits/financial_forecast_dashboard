import pandas as pd
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import FinancialRecord
from app.schemas.common import DashboardSummary
from app.services.forecast_service import ForecastService


class DashboardService:
    def __init__(self, db: Session):
        self.db = db

    def summary(self, horizon: int) -> DashboardSummary:
        rows = self.db.execute(select(FinancialRecord)).scalars().all()
        data = pd.DataFrame(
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
        if data.empty:
            ForecastService(self.db)._records_df()
        data["date"] = pd.to_datetime(data["date"])
        forecast = ForecastService(self.db).forecast(horizon)
        forecast_total = sum(point.forecast for point in forecast.points)
        recent_total = data.tail(min(len(data), horizon))["revenue"].sum()
        growth = ((forecast_total - recent_total) / recent_total * 100) if recent_total else 0
        expense_recent = data.tail(30)["expenses"].sum()
        expense_prior = data.tail(60).head(30)["expenses"].sum()
        expense_trend = (
            ((expense_recent - expense_prior) / expense_prior * 100) if expense_prior else 0
        )
        category_totals = data.groupby("category", as_index=False)["revenue"].sum()
        best_category = category_totals.sort_values("revenue", ascending=False).iloc[0]["category"]
        historical = (
            data.groupby("date", as_index=False)[["revenue", "expenses", "room_revenue"]]
            .sum()
            .tail(120)
        )
        category_comparison = category_totals.sort_values("revenue", ascending=False).to_dict(
            "records"
        )
        breakdown = category_comparison
        monthly = (
            data.assign(month=data["date"].dt.strftime("%Y-%m"))
            .groupby("month", as_index=False)[["revenue", "expenses", "room_revenue"]]
            .sum()
        )
        return DashboardSummary(
            total_revenue=round(float(data["revenue"].sum()), 2),
            forecast_growth_pct=round(float(growth), 2),
            expense_trend_pct=round(float(expense_trend), 2),
            best_performing_category=str(best_category),
            historical=[
                {
                    "date": row.date.date().isoformat(),
                    "revenue": round(float(row.revenue), 2),
                    "expenses": round(float(row.expenses), 2),
                    "room_revenue": round(float(row.room_revenue), 2),
                }
                for row in historical.itertuples(index=False)
            ],
            category_comparison=category_comparison,
            revenue_breakdown=breakdown,
            monthly_trends=monthly.to_dict("records"),
        )
