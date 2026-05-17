import { ArrowRight } from 'lucide-react';
import { FormEvent, useState } from 'react';
import { login } from '../services/api';

export function LoginPage({ onLogin }: { onLogin: () => void }) {
  const [username, setUsername] = useState('demo@hotel.ai');
  const [password, setPassword] = useState('demo123');
  const [error, setError] = useState('');
  async function submit(event: FormEvent) {
    event.preventDefault();
    try {
      await login(username, password);
      onLogin();
    } catch {
      setError('Invalid demo credentials');
    }
  }
  return (
    <div className="grid min-h-screen place-items-center bg-mist px-6 dark:bg-slate-950">
      <form onSubmit={submit} className="w-full max-w-md rounded-lg border border-slate-200 bg-white p-8 shadow-soft dark:border-slate-800 dark:bg-slate-900">
        <h1 className="text-2xl font-semibold text-ink dark:text-white">Bilvika Forecast AI</h1>
        <p className="mt-2 text-sm text-slate-500">Sign in to the demo finance workspace.</p>
        <label className="mt-6 block text-sm font-medium">Email</label>
        <input className="mt-2 w-full rounded-lg border border-slate-300 bg-transparent px-3 py-2" value={username} onChange={(e) => setUsername(e.target.value)} />
        <label className="mt-4 block text-sm font-medium">Password</label>
        <input className="mt-2 w-full rounded-lg border border-slate-300 bg-transparent px-3 py-2" type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
        {error && <p className="mt-3 text-sm text-red-600">{error}</p>}
        <button className="mt-6 flex w-full items-center justify-center gap-2 rounded-lg bg-accent px-4 py-2.5 font-medium text-white transition hover:bg-blue-700">
          Sign in <ArrowRight className="h-4 w-4" />
        </button>
      </form>
    </div>
  );
}
