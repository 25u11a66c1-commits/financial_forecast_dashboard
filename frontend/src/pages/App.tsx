import { useEffect, useState } from 'react';
import { ErrorBoundary } from '../components/ErrorBoundary';
import { DashboardLayout } from '../layouts/DashboardLayout';
import { restoreToken } from '../services/api';
import { DashboardPage } from './DashboardPage';
import { LoginPage } from './LoginPage';

export function App() {
  const [token, setToken] = useState<string | null>(null);
  const [dark, setDark] = useState(false);
  useEffect(() => {
    setToken(restoreToken());
  }, []);
  useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
  }, [dark]);
  if (!token) return <LoginPage onLogin={() => setToken(restoreToken())} />;
  return (
    <ErrorBoundary>
      <DashboardLayout dark={dark} setDark={setDark}>
        <DashboardPage />
      </DashboardLayout>
    </ErrorBoundary>
  );
}
