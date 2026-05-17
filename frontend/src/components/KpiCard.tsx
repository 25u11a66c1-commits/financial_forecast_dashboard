import type { LucideIcon } from 'lucide-react';

export function KpiCard({ title, value, detail, icon: Icon }: { title: string; value: string; detail: string; icon: LucideIcon }) {
  return (
    <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-soft transition hover:-translate-y-0.5 dark:border-slate-800 dark:bg-slate-900">
      <div className="flex items-center justify-between">
        <p className="text-sm text-slate-500 dark:text-slate-400">{title}</p>
        <Icon className="h-5 w-5 text-accent" />
      </div>
      <strong className="mt-3 block text-2xl font-semibold tracking-normal text-ink dark:text-white">{value}</strong>
      <p className="mt-2 text-sm text-slate-500 dark:text-slate-400">{detail}</p>
    </section>
  );
}
