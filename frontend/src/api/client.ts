import axios from 'axios'

const API_BASE = (import.meta as Record<string, Record<string, string>>).env?.VITE_API_URL ?? 'http://localhost:8000'

export const api = axios.create({
  baseURL: API_BASE,
  headers: { 'Content-Type': 'application/json' },
})

export interface Policy {
  id: string
  name: string
  policy_number: string
  policy_type: 'car' | 'health' | 'home' | 'life'
  insurer: string
  renewal_date: string
  premium_amount: string
  status: 'active' | 'expired' | 'pending'
  created_at: string
  updated_at: string
}

export interface Task {
  id: string
  policy_id: string
  title: string
  description: string | null
  due_date: string | null
  status: 'open' | 'done' | 'dismissed'
  task_type: 'renewal' | 'review' | 'followup'
  created_at: string
}

export interface Analysis {
  id: string
  policy_id: string
  result_json: {
    policy_type: string
    renewal_date: string | null
    coverage_summary: string
    potential_duplicates: string[]
    recommendations: string[]
    generated_tasks: Array<{
      title: string
      description: string
      task_type: string
      due_date: string | null
    }>
  }
  analyzed_at: string
}

export type PolicyCreate = Omit<Policy, 'id' | 'created_at' | 'updated_at'>
export type PolicyUpdate = Partial<Omit<Policy, 'id' | 'created_at' | 'updated_at'>>

export const policiesApi = {
  list: () => api.get<Policy[]>('/api/policies').then((r) => r.data),
  get: (id: string) => api.get<Policy>(`/api/policies/${id}`).then((r) => r.data),
  create: (data: PolicyCreate) => api.post<Policy>('/api/policies', data).then((r) => r.data),
  update: (id: string, data: PolicyUpdate) =>
    api.put<Policy>(`/api/policies/${id}`, data).then((r) => r.data),
  delete: (id: string) => api.delete(`/api/policies/${id}`),
  uploadDocument: (policyId: string, file: File) => {
    const formData = new FormData()
    formData.append('file', file)
    return api
      .post(`/api/documents/upload/${policyId}`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      })
      .then((r) => r.data)
  },
}

export const tasksApi = {
  list: (policyId?: string) => {
    const params = policyId ? { policy_id: policyId } : {}
    return api.get<Task[]>('/api/tasks', { params }).then((r) => r.data)
  },
  update: (id: string, status: string) =>
    api.put<Task>(`/api/tasks/${id}`, { status }).then((r) => r.data),
}

export const analysisApi = {
  analyze: (policyId: string, text: string) =>
    api.post<Analysis>(`/api/analysis/${policyId}`, { text }).then((r) => r.data),
  list: (policyId: string) =>
    api.get<Analysis[]>(`/api/analysis/${policyId}`).then((r) => r.data),
}
