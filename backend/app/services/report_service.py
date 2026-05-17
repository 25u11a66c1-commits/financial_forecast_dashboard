from sqlalchemy.orm import Session

from app.core.config import settings
from app.exports.reporting import ReportBuilder
from app.models import ExportedReport
from app.services.dashboard_service import DashboardService
from app.services.forecast_service import ForecastService
from app.services.insight_service import InsightService


class ReportService:
    def __init__(self, db: Session):
        self.db = db
        self.builder = ReportBuilder(settings.reports_dir)

    def pdf(self, horizon: int) -> str:
        summary = DashboardService(self.db).summary(horizon)
        forecast = ForecastService(self.db).forecast(horizon)
        insights = InsightService(self.db).generate(horizon)
        path = self.builder.pdf(summary, forecast, insights)
        self.db.add(ExportedReport(report_type="pdf", file_path=path, horizon=horizon))
        self.db.commit()
        return path

    def excel(self, horizon: int) -> str:
        summary = DashboardService(self.db).summary(horizon)
        forecast = ForecastService(self.db).forecast(horizon)
        insights = InsightService(self.db).generate(horizon)
        path = self.builder.excel(summary, forecast, insights)
        self.db.add(ExportedReport(report_type="excel", file_path=path, horizon=horizon))
        self.db.commit()
        return path
