const API_BASE = (process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000").replace(/\/$/, "");

type ChatTurn = { role: "user" | "assistant"; content: string };
type ChatResponse = {
  answer: string;
  source: string;
  mode: "live_ai" | "deterministic_fallback";
  demonstration: boolean;
  notice: string;
};

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    cache: "no-store",
  });
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    throw new Error(body?.detail || `Request failed (${response.status})`);
  }
  return response.json();
}

export const api = {
  getHealth: () => request<any>("/health"),
  getOverview: () => request<any>("/api/dashboard/overview"),
  getNeighborhoods: (search?: string) =>
    request<any>(`/api/neighborhoods${search ? `?search=${encodeURIComponent(search)}` : ""}`),
  getNeighborhood: (id: string) => request<any>(`/api/neighborhoods/${id}`),
  getDemandForecast: () => request<any>("/api/forecast/demand"),
  getStressForecast: () => request<any>("/api/forecast/water-stress"),
  getAnomalies: () => request<any>("/api/anomalies"),
  updateAnomaly: (id: string, status: string) =>
    request<any>(`/api/anomalies/${id}/status`, { method: "PATCH", body: JSON.stringify({ status }) }),
  getReports: () => request<any>("/api/reports"),
  createReport: (body: any) =>
    request<any>("/api/reports", { method: "POST", body: JSON.stringify(body) }),
  updateReport: (id: string, status: string) =>
    request<any>(`/api/reports/${id}/status`, { method: "PATCH", body: JSON.stringify({ status }) }),
  getRecommendations: () => request<any>("/api/recommendations"),
  getImpact: () => request<any>("/api/analytics/impact"),
  chat: (question: string, history: ChatTurn[] = []) =>
    request<ChatResponse>("/api/assistant/chat", {
      method: "POST",
      body: JSON.stringify({ question, history }),
    }),
  login: (email: string, password: string) =>
    request<any>("/api/auth/login", { method: "POST", body: JSON.stringify({ email, password }) }),
  getEnvironmentalIndicators: () => request<any>("/api/environment/indicators"),
  runFutureSimulation: (body: any) =>
    request<any>("/api/simulator/run", { method: "POST", body: JSON.stringify(body) }),
  getNearbyWater: (latitude: number, longitude: number, radiusKm: number) =>
    request<any>(`/api/nearby?latitude=${encodeURIComponent(latitude)}&longitude=${encodeURIComponent(longitude)}&radius_km=${radiusKm}`),
  getNearbySources: () => request<any>("/api/nearby/sources"),
  getLocationEnvironment: (latitude: number, longitude: number) =>
    request<any>(`/api/location/environment?latitude=${encodeURIComponent(latitude)}&longitude=${encodeURIComponent(longitude)}`),
};
