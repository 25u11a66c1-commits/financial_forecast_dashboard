from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import db_session, require_user
from app.schemas.common import DashboardSummary
from app.services.dashboard_service import DashboardService

router = APIRouter()


@router.get("/summary", response_model=DashboardSummary)
def summary(
    horizon: int = Query(90, ge=30, le=180),
    _: str = Depends(require_user),
    db: Session = Depends(db_session),
) -> DashboardSummary:
    return DashboardService(db).summary(horizon)
