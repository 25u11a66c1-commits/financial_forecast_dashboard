import { Download, LineChart, TrendingUp, Wallet, Waves } from 'lucide-react';
import { useState } from 'react';
import { CategoryBarChart } from '../charts/CategoryBarChart';
import { BreakdownPieChart } from '../charts/BreakdownPieChart';
import { LineForecastChart } from '../charts/LineForecastChart';
import { KpiCard } from '../components/KpiCard';
import { Skeleton } from '../components/Skeleton';
import { UploadDropzone } from '../components/UploadDropzone';
import { api } from '../services/api';
import { useDashboard, useForecast, useInsights, useUpload } from '../hooks/useDashboard';
import { money, pct } from '../utils/format';

export function DashboardPage() {
  const [horizon, setHorizon] = useState(90);
  const dashboard = useDashboard(horizon);
  const forecast = useForecast(horizon);
  const insights = useInsights(horizon);
  const upload = useUpload();
  const summary = dashboard.data;

  async function download(path: 'pdf' | 'excel') {
    const response = await api.get(`/reports/${path}?horizon=${horizon}`, { responseType: 'blob' });
    const url = URL.createObjectURL(response.data);
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = `financial_forecast_report.${path === 'pdf' ? 'pdf' : 'xlsx'}`;
    anchor.click();
    URL.revokeObjectURL(url);
  }

  if (dashboard.isLoading || forecast.isLoading) {
    return <div className="grid gap-4 md:grid-cols-4"><Skeleton className="h-32" /><Skeleton className="h-32" /><Skeleton className="h-32" /><Skeleton className="h-32" /></div>;
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col justify-between gap-4 md:flex-row md:items-end">
        <div>
          <h2 className="text-3xl font-semibold tracking-normal">Financial Forecast Dashboard</h2>
          <p className="mt-2 text-slate-500">Revenue, expenses, rooms, categories, and AI-readable CFO context.</p>
        </div>
        <div className="flex flex-wrap gap-2">
          {[30, 90, 180].map((value) => (
            <button key={value} onClick={() => setHorizon(value)} className={`rounded-lg px-4 py-2 text-sm font-medium ${horizon === value ? 'bg-accent text-white' : 'border border-slate-200 bg-white dark:border-slate-800 dark:bg-slate-900'}`}>{value}d</button>
          ))}
          <button onClick={() => download('pdf')} className="rounded-lg border border-slate-200 bg-white p-2 dark:border-slate-800 dark:bg-slate-900" aria-label="Download PDF"><Download className="h-5 w-5" /></button>
          <button onClick={() => download('excel')} className="rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm dark:border-slate-800 dark:bg-slate-900">XLSX</button>
        </div>
      </div>

      <UploadDropzone onFile={(file) => upload.mutate(file)} />
      {upload.isSuccess && <p className="text-sm text-emerald-600">Upload processed and dashboard refreshed.</p>}
      {upload.isError && <p className="text-sm text-red-600">Upload failed. Check required columns and file format.</p>}

      {summary && (
        <div className="grid gap-4 md:grid-cols-4">
          <KpiCard title="Total Revenue" value={money(summary.total_revenue)} detail="Historical uploaded revenue" icon={Wallet} />
          <KpiCard title="Forecast Growth" value={pct(summary.forecast_growth_pct)} detail={`${horizon}-day forecast vs recent period`} icon={TrendingUp} />
          <KpiCard title="Expense Trend" value={pct(summary.expense_trend_pct)} detail="Latest 30 days vs prior 30" icon={LineChart} />
          <KpiCard title="Best Category" value={summary.best_performing_category} detail="Top revenue contributor" icon={Waves} />
        </div>
      )}

      <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-soft dark:border-slate-800 dark:bg-slate-900">
        <h3 className="text-lg font-semibold">Historical vs Forecast</h3>
        {forecast.data && <LineForecastChart data={forecast.data.points} />}
      </section>

      <div className="grid gap-6 lg:grid-cols-2">
        <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-soft dark:border-slate-800 dark:bg-slate-900">
          <h3 className="text-lg font-semibold">Category Comparison</h3>
          {summary && <CategoryBarChart data={summary.category_comparison} />}
        </section>
        <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-soft dark:border-slate-800 dark:bg-slate-900">
          <h3 className="text-lg font-semibold">Revenue Breakdown</h3>
          {summary && <BreakdownPieChart data={summary.revenue_breakdown} />}
        </section>
      </div>

      <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-soft dark:border-slate-800 dark:bg-slate-900">
        <h3 className="text-lg font-semibold">AI Insights</h3>
        <div className="mt-4 grid gap-3 md:grid-cols-2">
          {insights.data?.map((insight) => (
            <article key={insight.id} className="rounded-lg border border-slate-200 p-4 dark:border-slate-800">
              <p className="font-medium">{insight.title}</p>
              <p className="mt-2 text-sm leading-6 text-slate-600 dark:text-slate-300">{insight.body}</p>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
