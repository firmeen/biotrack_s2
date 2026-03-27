const API_BASE = 'http://127.0.0.1:5000/api';

async function request(path) {
  const response = await fetch(`${API_BASE}${path}`);
  const payload = await response.json();
  if (!response.ok || !payload.success) {
    throw new Error(payload.message || 'API request failed');
  }
  return payload.data;
}

const api = {
  health: () => request('/health'),
  latest: () => request('/latest'),
  history: (date) => request(`/history?date=${encodeURIComponent(date)}`),
  events: (date) => request(`/events?date=${encodeURIComponent(date)}`),
  summary: (date) => request(`/summary?date=${encodeURIComponent(date)}`),
  chart: (date) => request(`/chart?date=${encodeURIComponent(date)}`),
};
