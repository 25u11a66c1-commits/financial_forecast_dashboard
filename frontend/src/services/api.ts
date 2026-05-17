import axios from 'axios';

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000/api/v1'
});

export function setToken(token: string | null) {
  if (token) api.defaults.headers.common.Authorization = `Bearer ${token}`;
  else delete api.defaults.headers.common.Authorization;
}

export async function login(username: string, password: string) {
  const { data } = await api.post<{ access_token: string }>('/auth/login', { username, password });
  setToken(data.access_token);
  localStorage.setItem('token', data.access_token);
  return data.access_token;
}

export function restoreToken() {
  const token = localStorage.getItem('token');
  setToken(token);
  return token;
}
