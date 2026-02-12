export type LanguageCode = 'fr' | 'en' | 'es' | 'it' | 'pt' | 'ru' | 'de'

export type LanguageInput = LanguageCode | 'auto'

export interface LanguageMeta {
  code: LanguageCode
  label: string
  nativeLabel: string
  voice: string
}

export const LANGUAGES: LanguageMeta[] = [
  { code: 'fr', label: 'Français', nativeLabel: 'Français', voice: 'fr-FR' },
  { code: 'en', label: 'Anglais', nativeLabel: 'English', voice: 'en-US' },
  { code: 'es', label: 'Espagnol', nativeLabel: 'Español', voice: 'es-ES' },
  { code: 'it', label: 'Italien', nativeLabel: 'Italiano', voice: 'it-IT' },
  { code: 'pt', label: 'Portugais', nativeLabel: 'Português', voice: 'pt-PT' },
  { code: 'ru', label: 'Russe', nativeLabel: 'Русский', voice: 'ru-RU' },
  { code: 'de', label: 'Allemand', nativeLabel: 'Deutsch', voice: 'de-DE' }
]

export const LANGUAGE_LABELS: Record<LanguageCode, LanguageMeta> = LANGUAGES.reduce(
  (acc, lang) => {
    acc[lang.code] = lang
    return acc
  },
  {} as Record<LanguageCode, LanguageMeta>
)
