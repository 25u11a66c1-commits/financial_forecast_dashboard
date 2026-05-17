import { render, screen } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { App } from './App';

test('renders login screen when no token exists', () => {
  localStorage.clear();
  render(
    <QueryClientProvider client={new QueryClient()}>
      <App />
    </QueryClientProvider>
  );
  expect(screen.getByText('Bilvika Forecast AI')).toBeInTheDocument();
});
