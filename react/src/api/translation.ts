import type { LanguageCode } from '../types'
import { apiFetch } from './client'

export type TranslationResponse = {
  translatedText: string
}

export async function requestTranslation({
  text,
  source,
  target,
}: {
  text: string
  source: LanguageCode
  target: LanguageCode
}): Promise<TranslationResponse> {
  return apiFetch<TranslationResponse>('/api/v1/translate', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      q: text,
      source,
      target,
      format: 'text',
    }),
  })
}
