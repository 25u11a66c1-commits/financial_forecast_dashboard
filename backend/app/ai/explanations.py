from openai import OpenAI

from app.core.config import settings
from app.schemas.common import DashboardSummary


class ExplanationEngine:
    def generate(self, summary: DashboardSummary, horizon: int) -> tuple[str, list[dict]]:
        if settings.openai_api_key:
            try:
                return "openai", self._openai(summary, horizon)
            except Exception:
                pass
        return "rules", self._rules(summary, horizon)

    def _openai(self, summary: DashboardSummary, horizon: int) -> list[dict]:
        client = OpenAI(api_key=settings.openai_api_key)
        prompt = (
            "Return five concise JSON-like hospitality finance insights. "
            f"Horizon: {horizon} days. Total revenue: {summary.total_revenue}. "
            f"Forecast growth: {summary.forecast_growth_pct}%. "
            f"Expense trend: {summary.expense_trend_pct}%. "
            f"Best category: {summary.best_performing_category}."
        )
        response = client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": "You are a CFO analytics assistant for hotels."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )
        text = response.choices[0].message.content or ""
        lines = [line.strip("- ").strip() for line in text.splitlines() if line.strip()]
        return [
            {"title": f"AI insight {index + 1}", "body": line[:700], "severity": "info"}
            for index, line in enumerate(lines[:5])
        ] or self._rules(summary, horizon)

    def _rules(self, summary: DashboardSummary, horizon: int) -> list[dict]:
        growth = summary.forecast_growth_pct
        expense = summary.expense_trend_pct
        direction = "increase" if growth >= 0 else "decline"
        expense_word = "rising" if expense > 3 else "stable" if expense > -3 else "improving"
        return [
            {
                "title": "Revenue outlook",
                "body": (
                    f"Revenue is expected to {direction} by {abs(growth):.1f}% "
                    f"over the next {horizon} days, based on recent daily demand "
                    "and weekly seasonality."
                ),
                "severity": "success" if growth >= 0 else "warning",
            },
            {
                "title": "Expense trend",
                "body": (
                    f"Expenses are {expense_word}; the latest 30-day expense "
                    f"run-rate moved {expense:.1f}% versus the prior comparable period."
                ),
                "severity": "warning" if expense > 5 else "info",
            },
            {
                "title": "Category driver",
                "body": (
                    f"{summary.best_performing_category} is the strongest current "
                    "contributor and should anchor pricing, staffing, and channel decisions."
                ),
                "severity": "success",
            },
            {
                "title": "Seasonality signal",
                "body": (
                    "Weekend and month-end patterns are materially influencing the forecast, "
                    "which is typical for hospitality occupancy and banquet demand."
                ),
                "severity": "info",
            },
            {
                "title": "Management action",
                "body": (
                    "Monitor categories with revenue growth below expense growth, because "
                    "margin compression can hide behind healthy top-line performance."
                ),
                "severity": "info",
            },
        ]
