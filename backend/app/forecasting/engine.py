from dataclasses import dataclass
from datetime import timedelta

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.preprocessing import LabelEncoder

try:
    from prophet import Prophet
except Exception:  # pragma: no cover
    Prophet = None

try:
    from xgboost import XGBRegressor
except Exception:  # pragma: no cover
    from sklearn.ensemble import GradientBoostingRegressor as XGBRegressor


@dataclass
class ForecastResult:
    points: pd.DataFrame
    metrics: dict[str, float]


def _metrics(actual: pd.Series, predicted: pd.Series) -> dict[str, float]:
    if actual.empty:
        return {"mae": 0.0, "rmse": 0.0, "mape": 0.0}
    mae = float(mean_absolute_error(actual, predicted))
    rmse = float(np.sqrt(mean_squared_error(actual, predicted)))
    denominator = actual.replace(0, np.nan)
    mape = float((np.abs((actual - predicted) / denominator).dropna().mean() or 0) * 100)
    return {"mae": round(mae, 2), "rmse": round(rmse, 2), "mape": round(mape, 2)}


class ForecastEngine:
    def forecast_metric(self, records: pd.DataFrame, metric: str, horizon: int) -> ForecastResult:
        daily = records.groupby("date", as_index=False)[metric].sum().rename(columns={metric: "y"})
        daily["ds"] = pd.to_datetime(daily["date"])
        daily = daily[["ds", "y"]].sort_values("ds")
        if len(daily) < 14 or Prophet is None:
            return self._naive_forecast(daily, horizon)

        train = daily.iloc[:-7] if len(daily) > 21 else daily
        validation = daily.iloc[-7:] if len(daily) > 21 else daily.tail(0)
        try:
            model = Prophet(
                yearly_seasonality=True,
                weekly_seasonality=True,
                daily_seasonality=False,
                interval_width=0.85,
            )
            model.fit(train)
            future = model.make_future_dataframe(periods=horizon, freq="D")
            forecast = model.predict(future)
        except Exception:
            return self._naive_forecast(daily, horizon)
        validation_metrics = {"mae": 0.0, "rmse": 0.0, "mape": 0.0}
        if not validation.empty:
            scored = forecast[forecast["ds"].isin(validation["ds"])]
            validation_metrics = _metrics(
                validation["y"].reset_index(drop=True), scored["yhat"].reset_index(drop=True)
            )
        future_only = forecast.tail(horizon)[["ds", "yhat", "yhat_lower", "yhat_upper"]].copy()
        future_only["yhat"] = future_only["yhat"].clip(lower=0)
        future_only["yhat_lower"] = future_only["yhat_lower"].clip(lower=0)
        future_only["yhat_upper"] = future_only["yhat_upper"].clip(lower=0)
        return ForecastResult(future_only, validation_metrics)

    def _naive_forecast(self, daily: pd.DataFrame, horizon: int) -> ForecastResult:
        recent = daily.tail(28).copy()
        growth = recent["y"].pct_change().replace([np.inf, -np.inf], np.nan).dropna().mean()
        growth = float(np.nan_to_num(growth, nan=0.001))
        weekly = recent.groupby(recent["ds"].dt.dayofweek)["y"].mean()
        start = daily["ds"].max() + timedelta(days=1)
        rows = []
        for index in range(horizon):
            ds = start + timedelta(days=index)
            base = float(weekly.get(ds.dayofweek, recent["y"].mean()))
            yhat = max(base * ((1 + growth) ** index), 0)
            rows.append(
                {"ds": ds, "yhat": yhat, "yhat_lower": yhat * 0.9, "yhat_upper": yhat * 1.1}
            )
        return ForecastResult(pd.DataFrame(rows), {"mae": 0.0, "rmse": 0.0, "mape": 0.0})

    def forecast_categories(self, records: pd.DataFrame, horizon: int) -> pd.DataFrame:
        df = records.copy()
        df["date"] = pd.to_datetime(df["date"])
        grouped = df.groupby(["date", "category"], as_index=False)["revenue"].sum()
        encoder = LabelEncoder()
        grouped["category_id"] = encoder.fit_transform(grouped["category"])
        features = self._date_features(grouped["date"])
        features["category_id"] = grouped["category_id"]
        target = grouped["revenue"]

        model = XGBRegressor(
            n_estimators=160, max_depth=3, learning_rate=0.06, objective="reg:squarederror"
        )
        model.fit(features, target)

        last_date = grouped["date"].max()
        categories = grouped["category"].unique()
        rows = []
        for day in range(1, horizon + 1):
            forecast_date = last_date + timedelta(days=day)
            for category in categories:
                category_id = int(encoder.transform([category])[0])
                feature = self._date_features(pd.Series([forecast_date]))
                feature["category_id"] = category_id
                yhat = float(max(model.predict(feature)[0], 0))
                rows.append(
                    {
                        "date": forecast_date.date(),
                        "category": category,
                        "forecast": round(yhat, 2),
                        "confidence": 0.78,
                    }
                )
        return pd.DataFrame(rows)

    def _date_features(self, dates: pd.Series) -> pd.DataFrame:
        dates = pd.to_datetime(dates)
        return pd.DataFrame(
            {
                "dayofweek": dates.dt.dayofweek,
                "month": dates.dt.month,
                "quarter": dates.dt.quarter,
                "day": dates.dt.day,
                "is_weekend": dates.dt.dayofweek.isin([5, 6]).astype(int),
            }
        )
