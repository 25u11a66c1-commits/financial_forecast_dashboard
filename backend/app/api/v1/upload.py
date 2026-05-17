from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import db_session, require_user
from app.schemas.common import UploadResponse
from app.services.upload_service import UploadService

router = APIRouter()


@router.post("", response_model=UploadResponse)
async def upload_file(
    file: UploadFile = File(...),
    _: str = Depends(require_user),
    db: Session = Depends(db_session),
) -> UploadResponse:
    return await UploadService(db).process_upload(file)
