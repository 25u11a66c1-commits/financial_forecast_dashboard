from pathlib import Path

import pandas as pd

from app.db.session import SessionLocal
from app.models import FinancialRecord, UploadedDataset
from app.preprocessing.pipeline import FinancialPreprocessor


def build_seed_data() -> pd.DataFrame:
    sample = Path("sample_data/hotel_finance_sample.csv")
    if sample.exists():
        sample_df = pd.read_csv(sample)
        if sample_df["date"].nunique() >= 60:
            return sample_df
    dates = pd.date_range("2025-01-01", periods=220, freq="D")
    rows = []
    for i, date in enumerate(dates):
        weekend = 1.18 if date.dayofweek >= 5 else 1.0
        seasonal = (
            1 + 0.12 * pd.Series([i / 18]).map(lambda x: __import__("math").sin(float(x))).iloc[0]
        )
        room = round((39000 + i * 95) * weekend * seasonal, 2)
        fb = round((11000 + i * 22) * weekend, 2)
        spa = round((3300 + i * 8) * (1.08 if date.dayofweek >= 5 else 1), 2)
        for category, revenue, room_revenue in [
            ("Room Revenue", room, room),
            ("F&B", fb, 0),
            ("Spa", spa, 0),
            ("Events", round(fb * (0.55 if date.dayofweek in [4, 5] else 0.2), 2), 0),
        ]:
            rows.append(
                {
                    "date": date.date().isoformat(),
                    "property": "Bilvika Grand",
                    "category": category,
                    "revenue": revenue,
                    "expenses": round(revenue * (0.42 if category == "Room Revenue" else 0.62), 2),
                    "room_revenue": room_revenue,
                    "notes": "seed",
                }
            )
    return pd.DataFrame(rows)


def main() -> None:
    db = SessionLocal()
    try:
        if db.query(FinancialRecord).count() > 0:
            return
        df, report = FinancialPreprocessor().clean(build_seed_data())
        dataset = UploadedDataset(
            filename="hotel_finance_sample.csv", row_count=len(df), validation_report=report
        )
        db.add(dataset)
        db.flush()
        db.bulk_save_objects(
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
                for row in df.itertuples(index=False)
            ]
        )
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    main()
