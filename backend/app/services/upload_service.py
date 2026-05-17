from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.models import FinancialRecord, UploadedDataset
from app.preprocessing.pipeline import FinancialPreprocessor, PreprocessingError
from app.schemas.common import UploadResponse


class UploadService:
    def __init__(self, db: Session):
        self.db = db
        self.preprocessor = FinancialPreprocessor()

    async def process_upload(self, file: UploadFile) -> UploadResponse:
        raw = await file.read()
        try:
            df = self.preprocessor.load(file.filename or "upload.csv", raw)
            cleaned, report = self.preprocessor.clean(df)
        except PreprocessingError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

        dataset = UploadedDataset(
            filename=file.filename or "upload.csv",
            row_count=len(cleaned),
            validation_report=report,
        )
        self.db.add(dataset)
        self.db.flush()
        self.db.bulk_save_objects(
            [
                FinancialRecord(
                    dataset_id=dataset.id,
                    date=row.date.date(),
                    property=row.property,
                    category=row.category,
                    revenue=float(row.revenue),
                    expenses=float(row.expenses),
                    room_revenue=float(row.room_revenue),
                )
                for row in cleaned.itertuples(index=False)
            ]
        )
        self.db.commit()
        return UploadResponse(
            dataset_id=dataset.id, row_count=len(cleaned), validation_report=report
        )
