from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import db_session, require_user
from app.schemas.common import CategoryForecastPoint, ForecastResponse
from app.services.forecast_service import ForecastService

router = APIRouter()


@router.get("", response_model=ForecastResponse)
def get_forecast(
    horizon: int = Query(90, ge=30, le=180),
    _: str = Depends(require_user),
    db: Session = Depends(db_session),
) -> ForecastResponse:
    return ForecastService(db).forecast(horizon)


@router.get("/category", response_model=list[CategoryForecastPoint])
def get_category_forecast(
    horizon: int = Query(90, ge=30, le=180),
    _: str = Depends(require_user),
    db: Session = Depends(db_session),
) -> list[CategoryForecastPoint]:
    return ForecastService(db).category_forecast(horizon)
