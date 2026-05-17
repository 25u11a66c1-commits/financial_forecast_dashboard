import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { api } from '../services/api';
import type { DashboardSummary, ForecastResponse, Insight } from '../types';

export function useDashboard(horizon: number) {
  return useQuery({
    queryKey: ['dashboard', horizon],
    queryFn: async () => (await api.get<DashboardSummary>(`/dashboard/summary?horizon=${horizon}`)).data
  });
}

export function useForecast(horizon: number) {
  return useQuery({
    queryKey: ['forecast', horizon],
    queryFn: async () => (await api.get<ForecastResponse>(`/forecast?horizon=${horizon}`)).data
  });
}

export function useInsights(horizon: number) {
  return useQuery({
    queryKey: ['insights', horizon],
    queryFn: async () => (await api.get<Insight[]>(`/insights?horizon=${horizon}`)).data
  });
}

export function useUpload() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (file: File) => {
      const form = new FormData();
      form.append('file', file);
      return (await api.post('/upload', form)).data;
    },
    onSuccess: () => queryClient.invalidateQueries()
  });
}
