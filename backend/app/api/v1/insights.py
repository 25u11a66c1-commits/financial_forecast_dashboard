from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import db_session, require_user
from app.schemas.common import InsightOut
from app.services.insight_service import InsightService

router = APIRouter()


@router.get("", response_model=list[InsightOut])
def insights(
    horizon: int = Query(90, ge=30, le=180),
    _: str = Depends(require_user),
    db: Session = Depends(db_session),
) -> list[InsightOut]:
    return InsightService(db).generate(horizon)
