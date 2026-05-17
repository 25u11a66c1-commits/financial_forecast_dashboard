from fastapi import APIRouter, Depends, Query
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.api.deps import db_session, require_user
from app.services.report_service import ReportService

router = APIRouter()


@router.get("/pdf")
def pdf_report(
    horizon: int = Query(90, ge=30, le=180),
    _: str = Depends(require_user),
    db: Session = Depends(db_session),
) -> FileResponse:
    path = ReportService(db).pdf(horizon)
    return FileResponse(
        path, media_type="application/pdf", filename="financial_forecast_report.pdf"
    )


@router.get("/excel")
def excel_report(
    horizon: int = Query(90, ge=30, le=180),
    _: str = Depends(require_user),
    db: Session = Depends(db_session),
) -> FileResponse:
    path = ReportService(db).excel(horizon)
    return FileResponse(
        path,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="financial_forecast_report.xlsx",
    )
