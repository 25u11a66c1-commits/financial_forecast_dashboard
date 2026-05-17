from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.schemas.common import DashboardSummary, ForecastResponse, InsightOut


class ReportBuilder:
    def __init__(self, reports_dir: str):
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def pdf(
        self, summary: DashboardSummary, forecast: ForecastResponse, insights: list[InsightOut]
    ) -> str:
        path = self.reports_dir / "financial_forecast_report.pdf"
        doc = SimpleDocTemplate(str(path), pagesize=letter)
        styles = getSampleStyleSheet()
        story = [Paragraph("AI Financial Forecast Report", styles["Title"]), Spacer(1, 12)]
        kpis = [
            ["Total Revenue", f"${summary.total_revenue:,.0f}"],
            ["Forecast Growth", f"{summary.forecast_growth_pct:.1f}%"],
            ["Expense Trend", f"{summary.expense_trend_pct:.1f}%"],
            ["Best Category", summary.best_performing_category],
        ]
        table = Table(kpis)
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
                ]
            )
        )
        story.extend([table, Spacer(1, 14), Paragraph("AI Insights", styles["Heading2"])])
        for insight in insights:
            story.append(Paragraph(f"<b>{insight.title}</b>: {insight.body}", styles["BodyText"]))
            story.append(Spacer(1, 6))
        story.append(Paragraph("Forecast Table", styles["Heading2"]))
        rows = [["Date", "Metric", "Forecast", "Lower", "Upper"]]
        for point in forecast.points[:20]:
            rows.append(
                [
                    point.date.isoformat(),
                    point.metric,
                    f"{point.forecast:,.0f}",
                    f"{point.lower:,.0f}",
                    f"{point.upper:,.0f}",
                ]
            )
        forecast_table = Table(rows, repeatRows=1)
        forecast_table.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eefc")),
                ]
            )
        )
        story.append(forecast_table)
        doc.build(story)
        return str(path)

    def excel(
        self, summary: DashboardSummary, forecast: ForecastResponse, insights: list[InsightOut]
    ) -> str:
        path = self.reports_dir / "financial_forecast_report.xlsx"
        with pd.ExcelWriter(path, engine="xlsxwriter") as writer:
            pd.DataFrame(
                [
                    summary.model_dump(
                        exclude={
                            "historical",
                            "category_comparison",
                            "revenue_breakdown",
                            "monthly_trends",
                        }
                    )
                ]
            ).to_excel(writer, sheet_name="KPIs", index=False)
            pd.DataFrame([point.model_dump() for point in forecast.points]).to_excel(
                writer, sheet_name="Forecast", index=False
            )
            pd.DataFrame([insight.model_dump() for insight in insights]).to_excel(
                writer, sheet_name="Insights", index=False
            )
            pd.DataFrame(summary.category_comparison).to_excel(
                writer, sheet_name="Categories", index=False
            )
        return str(path)
