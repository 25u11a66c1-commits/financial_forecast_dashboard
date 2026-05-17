from io import BytesIO

import pandas as pd

REQUIRED_COLUMNS = {"date", "category", "revenue", "expenses", "room_revenue"}


class PreprocessingError(ValueError):
    pass


class FinancialPreprocessor:
    def load(self, filename: str, raw: bytes) -> pd.DataFrame:
        lower = filename.lower()
        if lower.endswith(".csv"):
            return pd.read_csv(BytesIO(raw))
        if lower.endswith((".xlsx", ".xls")):
            return pd.read_excel(BytesIO(raw))
        raise PreprocessingError("Unsupported file type. Upload CSV or XLSX.")

    def clean(self, df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
        df = df.copy()
        df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]
        missing_columns = sorted(REQUIRED_COLUMNS.difference(df.columns))
        if missing_columns:
            raise PreprocessingError(f"Missing required columns: {', '.join(missing_columns)}")

        original_rows = len(df)
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        invalid_dates = int(df["date"].isna().sum())
        df = df.dropna(subset=["date"])

        numeric_columns = ["revenue", "expenses", "room_revenue"]
        missing_values: dict[str, int] = {}
        for column in numeric_columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
            missing_values[column] = int(df[column].isna().sum())
            df[column] = df[column].fillna(df[column].median() if df[column].notna().any() else 0)
            df[column] = df[column].clip(lower=0)

        df["category"] = df["category"].fillna("Uncategorized").astype(str).str.strip().str.title()
        df["property"] = df.get("property", "Demo Hotel")
        df["property"] = df["property"].fillna("Demo Hotel").astype(str).str.strip()

        duplicate_rows = int(df.duplicated(subset=["date", "property", "category"]).sum())
        df = df.drop_duplicates(subset=["date", "property", "category"], keep="last")
        df = df.sort_values("date")

        report = {
            "original_rows": original_rows,
            "cleaned_rows": len(df),
            "invalid_dates": invalid_dates,
            "missing_values": missing_values,
            "duplicates_removed": duplicate_rows,
            "categories": sorted(df["category"].unique().tolist()),
        }
        return df, report
