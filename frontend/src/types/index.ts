export type ForecastPoint = {
  date: string;
  metric: string;
  actual: number | null;
  forecast: number;
  lower: number;
  upper: number;
};

export type ForecastResponse = {
  horizon: number;
  metrics: { mae: number; rmse: number; mape: number };
  points: ForecastPoint[];
};

export type DashboardSummary = {
  total_revenue: number;
  forecast_growth_pct: number;
  expense_trend_pct: number;
  best_performing_category: string;
  historical: Array<Record<string, string | number>>;
  category_comparison: Array<{ category: string; revenue: number }>;
  revenue_breakdown: Array<{ category: string; revenue: number }>;
  monthly_trends: Array<Record<string, string | number>>;
};

export type Insight = {
  id: number;
  title: string;
  body: string;
  severity: 'info' | 'success' | 'warning';
  source: string;
  created_at: string;
};
