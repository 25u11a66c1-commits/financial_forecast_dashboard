import pandas as pd

from app.preprocessing.pipeline import FinancialPreprocessor


def test_preprocessor_cleans_required_financial_data():
    df = pd.DataFrame(
        {
            "Date": ["2025-01-01", "bad"],
            "Category": [" room revenue ", "F&B"],
            "Revenue": [1000, None],
            "Expenses": [400, 200],
            "Room Revenue": [1000, 0],
        }
    )
    cleaned, report = FinancialPreprocessor().clean(df)
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["category"] == "Room Revenue"
    assert report["invalid_dates"] == 1
