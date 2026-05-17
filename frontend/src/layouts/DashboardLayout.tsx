import { BarChart3, Moon, Sun } from 'lucide-react';
import type { ReactNode } from 'react';

export function DashboardLayout({ children, dark, setDark }: { children: ReactNode; dark: boolean; setDark: (value: boolean) => void }) {
  return (
    <div className="min-h-screen bg-mist text-ink dark:bg-slate-950 dark:text-white">
      <header className="sticky top-0 z-10 border-b border-slate-200 bg-white/90 backdrop-blur dark:border-slate-800 dark:bg-slate-950/90">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div className="flex items-center gap-3">
            <span className="rounded-lg bg-accent p-2 text-white"><BarChart3 className="h-5 w-5" /></span>
            <div>
              <h1 className="text-lg font-semibold">Bilvika Forecast AI</h1>
              <p className="text-xs text-slate-500">Hospitality finance analytics</p>
            </div>
          </div>
          <button aria-label="Toggle theme" className="rounded-lg border border-slate-200 p-2 dark:border-slate-800" onClick={() => setDark(!dark)}>
            {dark ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
          </button>
        </div>
      </header>
      <main className="mx-auto max-w-7xl px-6 py-6">{children}</main>
    </div>
  );
}
