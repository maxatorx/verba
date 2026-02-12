export type ApiError = {
  message: string
  details?: Record<string, string[]>
}

export class ApiErrorResponse extends Error {
  status: number
  details?: Record<string, string[]>

  constructor(message: string, status: number, details?: Record<string, string[]>) {
    super(message)
    this.name = 'ApiErrorResponse'
    this.status = status
    this.details = details
  }
}

const rawBaseUrl = (import.meta.env.VITE_API_BASE_URL as string | undefined)?.trim()
const apiBaseUrl = rawBaseUrl ? rawBaseUrl.replace(/\/+$/, '') : ''

export async function apiFetch<T>(path: string, init: RequestInit): Promise<T> {
  const url = apiBaseUrl ? `${apiBaseUrl}${path}` : path
  const response = await fetch(url, init)

  if (!response.ok) {
    let payload: unknown = null
    try {
      payload = await response.json()
    } catch {
      // ignore invalid JSON
    }

    const errorPayload = payload as { error?: ApiError; message?: string } | null
    const errorMessage = errorPayload?.error?.message || errorPayload?.message || response.statusText
    const errorDetails = errorPayload?.error?.details
    throw new ApiErrorResponse(errorMessage, response.status, errorDetails)
  }

  return (await response.json()) as T
}
