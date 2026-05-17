from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.ai.explanations import ExplanationEngine
from app.models import AIInsight
from app.schemas.common import InsightOut
from app.services.dashboard_service import DashboardService


class InsightService:
    def __init__(self, db: Session):
        self.db = db
        self.engine = ExplanationEngine()

    def generate(self, horizon: int) -> list[InsightOut]:
        summary = DashboardService(self.db).summary(horizon)
        source, items = self.engine.generate(summary, horizon)
        self.db.execute(delete(AIInsight).where(AIInsight.horizon == horizon))
        self.db.bulk_save_objects(
            [
                AIInsight(
                    horizon=horizon,
                    title=item["title"],
                    body=item["body"],
                    severity=item.get("severity", "info"),
                    source=source,
                )
                for item in items
            ]
        )
        self.db.commit()
        rows = (
            self.db.execute(select(AIInsight).where(AIInsight.horizon == horizon)).scalars().all()
        )
        return [InsightOut.model_validate(row) for row in rows]
