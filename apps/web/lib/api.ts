const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function fetchJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export type OverviewMetrics = {
  total_students: number;
  released_modules: number;
  released_contents: number;
  overall_progress_percent: number;
  average_score: number;
  average_utility_rating: number;
  feedback_count: number;
  pending_submissions: number;
};

export type ContentSummary = {
  content_id: string;
  content_name: string;
  is_released: boolean;
  status_label: string;
  completion_rate: number;
  average_score: number;
  average_utility_rating: number;
  feedback_count: number;
};

export type ModuleMetric = {
  module_id: string;
  module_name: string;
  is_released: boolean;
  status_label: string;
  content_count: number;
  completion_rate: number;
  average_score: number;
  average_utility_rating: number;
  average_completion_days: number;
  feedback_count: number;
  contents: ContentSummary[];
};

export type AreaMetric = {
  area: string;
  students: number;
  completion_rate: number;
  average_score: number;
  average_utility_rating: number;
  feedback_count: number;
};

export type StudentRow = {
  student_id: string;
  student_email: string;
  student_name: string;
  area: string;
  completed_contents: number;
  pending_contents: number;
  average_score: number;
  latest_activity: string | null;
};

export type FeedbackItem = {
  response_id: string;
  content_id: string;
  content_name: string;
  module_name: string;
  module_id: string;
  area: string;
  utility_rating: number;
  feedback_text: string;
  submitted_at: string;
};

export type HeatmapContent = {
  content_id: string;
  content_name: string;
  module_id: string;
  module_name: string;
};

export type HeatmapCell = {
  content_id: string;
  content_name: string;
  completion_percent: number;
  participants: number;
};

export type HeatmapRow = {
  area: string;
  participants: number;
  cells: HeatmapCell[];
};

export type HeatmapMetrics = {
  contents: HeatmapContent[];
  rows: HeatmapRow[];
};

export function fetchOverview() {
  return fetchJson<OverviewMetrics>("/metrics/overview");
}

export function fetchModules() {
  return fetchJson<ModuleMetric[]>("/metrics/modules");
}

export function fetchAreas() {
  return fetchJson<AreaMetric[]>("/metrics/areas");
}

export function fetchHeatmap() {
  return fetchJson<HeatmapMetrics>("/metrics/heatmap");
}

type StudentFilters = {
  module_id?: string;
  content_id?: string;
  area?: string;
};

export function fetchStudents(filters: StudentFilters) {
  const params = new URLSearchParams();
  if (filters.module_id) params.set("module_id", filters.module_id);
  if (filters.content_id) params.set("content_id", filters.content_id);
  if (filters.area) params.set("area", filters.area);
  const query = params.toString();
  return fetchJson<StudentRow[]>(`/students${query ? `?${query}` : ""}`);
}

type FeedbackFilters = {
  module_id?: string;
  content_id?: string;
  area?: string;
  rating?: string;
};

export function fetchFeedback(filters: FeedbackFilters) {
  const params = new URLSearchParams();
  if (filters.module_id) params.set("module_id", filters.module_id);
  if (filters.content_id) params.set("content_id", filters.content_id);
  if (filters.area) params.set("area", filters.area);
  if (filters.rating) params.set("rating", filters.rating);
  const query = params.toString();
  return fetchJson<FeedbackItem[]>(`/feedback${query ? `?${query}` : ""}`);
}
