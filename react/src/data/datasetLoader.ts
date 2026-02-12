import type { Entry, EntryMeta, TermsByLanguage, Variant } from '../types'
import { LANGUAGES, type LanguageCode } from '../types'

type RawEntry = {
  id?: unknown
  meta?: unknown
  terms?: unknown
}

const TYPE_VALUES = new Set<EntryMeta['type']>(['mot', 'expression', 'phrase'])
const REGISTER_VALUES = new Set<EntryMeta['register']>(['neutre', 'familier', 'argot', 'soutenu'])

const ISO_LANGS = LANGUAGES.map((lang) => lang.code)

export function parseDataset(raw: unknown): Entry[] {
  if (!Array.isArray(raw)) {
    throw new Error('Le dataset doit être un tableau.')
  }

  return raw.map((item) => sanitizeEntry(item))
}

export function importDatasetFromString(payload: string): Entry[] {
  const parsed = JSON.parse(payload)
  return parseDataset(parsed)
}

export function exportDataset(entries: Entry[]): string {
  return JSON.stringify(entries, null, 2)
}

function sanitizeEntry(value: RawEntry): Entry {
  if (!isRecord(value)) {
    throw new Error('Entrée invalide dans le dataset.')
  }

  const id = typeof value.id === 'string' && value.id.trim() ? value.id : undefined
  if (!id) {
    throw new Error('Chaque entrée doit avoir un identifiant.')
  }

  const meta = sanitizeMeta(value.meta)
  const terms = sanitizeTerms(value.terms)

  if (!terms.fr?.length) {
    throw new Error(`L'entrée « ${id} » doit contenir au minimum une variante française.`)
  }

  const hasAdditionalLanguage = Object.entries(terms).some(
    ([lang, variants]) => lang !== 'fr' && Boolean(variants?.length),
  )

  if (!hasAdditionalLanguage) {
    throw new Error(`L'entrée « ${id} » doit associer au moins une autre langue en plus du français.`)
  }

  return { id, meta, terms }
}

function sanitizeMeta(value: unknown): EntryMeta {
  if (!isRecord(value)) {
    throw new Error('Métadonnée manquante ou invalide.')
  }

  const category = typeof value.category === 'string' ? value.category.trim() : ''
  const type = typeof value.type === 'string' ? (value.type.trim() as EntryMeta['type']) : undefined
  const register = typeof value.register === 'string' ? (value.register.trim() as EntryMeta['register']) : undefined

  if (!category || !type || !register) {
    throw new Error('Chaque entrée doit définir category, type et register.')
  }

  if (!TYPE_VALUES.has(type)) {
    throw new Error(`Type inconnu: ${type}`)
  }

  if (!REGISTER_VALUES.has(register)) {
    throw new Error(`Register inconnu: ${register}`)
  }

  const tags = Array.isArray(value.tags)
    ? value.tags.filter((tag): tag is string => typeof tag === 'string' && Boolean(tag.trim()))
    : undefined

  return { category, type, register, ...(tags?.length ? { tags } : {}) }
}

function sanitizeTerms(value: unknown): TermsByLanguage {
  if (!isRecord(value)) {
    throw new Error('Champ terms invalide.')
  }

  const terms: TermsByLanguage = {}
  for (const lang of ISO_LANGS) {
    const variants = value[lang]
    if (!Array.isArray(variants) || !variants.length) {
      continue
    }

    const sanitized = variants
      .map((variant) => sanitizeVariant(variant))
      .filter((variant): variant is Variant => Boolean(variant))

    if (sanitized.length) {
      terms[lang as LanguageCode] = sanitized
    }
  }

  return terms
}

function sanitizeVariant(value: unknown): Variant | null {
  if (!isRecord(value)) {
    return null
  }

  const text = typeof value.text === 'string' ? value.text.trim() : ''
  const usage = typeof value.usage === 'string' ? value.usage.trim() : ''
  const exampleTarget = typeof value.exampleTarget === 'string' ? value.exampleTarget.trim() : ''
  const exampleFr = typeof value.exampleFr === 'string' ? value.exampleFr.trim() : ''

  if (!text || !usage || !exampleTarget || !exampleFr) {
    return null
  }

  const registerOverride =
    typeof value.registerOverride === 'string' && REGISTER_VALUES.has(value.registerOverride as EntryMeta['register'])
      ? (value.registerOverride as EntryMeta['register'])
      : undefined

  const notes = typeof value.notes === 'string' && value.notes.trim() ? value.notes.trim() : undefined

  return {
    text,
    usage,
    exampleTarget,
    exampleFr,
    ...(registerOverride ? { registerOverride } : {}),
    ...(notes ? { notes } : {}),
  }
}

function isRecord(value: unknown): value is Record<string, any> {
  return typeof value === 'object' && value !== null
}
