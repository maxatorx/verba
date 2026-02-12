import type { LanguageCode } from '../types'
import { requestTranslation } from '../api/translation'

const cache = new Map<string, Promise<string>>()
const rawEndpoint = (import.meta.env.VITE_TRANSLATE_URL as string | undefined)?.trim() ?? undefined
const isDisabled = rawEndpoint === ''
export const isTranslationConfigured = !isDisabled

type TranslateParams = {
  text: string
  source: LanguageCode
  target: LanguageCode
}

export async function translateText({ text, source, target }: TranslateParams): Promise<string> {
  if (!isTranslationConfigured) {
    throw new Error('Service de traduction désactivé.')
  }

  const trimmed = text.trim()
  if (!trimmed) {
    throw new Error('Texte vide.')
  }

  const key = `${source}:${target}:${trimmed}`
  const existing = cache.get(key)
  if (existing) {
    return existing
  }

  const request = requestTranslation({ text: trimmed, source, target })
    .then((data) => {
      if (!data.translatedText) {
        throw new Error("La traduction n'est pas disponible.")
      }
      return data.translatedText
    })
    .finally(() => {
      cache.delete(key)
    })

  cache.set(key, request)
  return request
}
