const API = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

export async function api(path, { token, method = 'GET', body, formData, params } = {}) {
  const url = new URL(path, API)
  Object.entries(params || {}).forEach(([key, value]) => url.searchParams.set(key, value))
  const headers = token ? { Authorization: `Bearer ${token}` } : {}
  if (body) headers['Content-Type'] = 'application/json'
  const response = await fetch(url, { method, headers, body: formData || (body && JSON.stringify(body)) })
  const result = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(result.detail || `Request failed (${response.status})`)
  return result
}
