import type { Entry } from '../types'
import { LANGUAGES, type LanguageCode, type LanguageInput } from '../types'
import { containsCyrillic, normalizeText } from './normalize'

export interface SearchHit {
  entryId: string
  lang: LanguageCode
  variantIndex: number
  normalized: string
}

export interface SearchIndex {
  lookup: Map<string, SearchHit[]>
  keys: Array<{ normalized: string; hits: SearchHit[] }>
}

export interface SearchMatch {
  lang: LanguageCode
  variantIndex: number
  score: number
  text: string
}

export interface SearchResult {
  entry: Entry
  matches: SearchMatch[]
  score: number
  primaryMatch: SearchMatch
}

export interface SearchResponse {
  results: SearchResult[]
  effectiveLanguage: LanguageCode
}

const MATCH_WEIGHTS = {
  exact: 3,
  startsWith: 2,
  includes: 1,
} as const

const LANGUAGE_CODES = LANGUAGES.map((lang) => lang.code)

export function buildIndex(entries: Entry[]): SearchIndex {
  const lookup = new Map<string, SearchHit[]>()

  for (const entry of entries) {
    for (const lang of LANGUAGE_CODES) {
      const variants = entry.terms[lang]
      if (!variants?.length) continue

      variants.forEach((variant, variantIndex) => {
        const normalized = normalizeText(variant.text)
        if (!normalized) return
        const hit: SearchHit = { entryId: entry.id, lang, variantIndex, normalized }
        const list = lookup.get(normalized)
        if (list) {
          list.push(hit)
        } else {
          lookup.set(normalized, [hit])
        }
      })
    }
  }

  return {
    lookup,
    keys: Array.from(lookup.entries()).map(([normalized, hits]) => ({ normalized, hits })),
  }
}

export function searchEntries(
  query: string,
  options: { entries: Entry[]; index: SearchIndex; sourceLanguage: LanguageInput },
): SearchResponse {
  const normalizedQuery = normalizeText(query)
  const hasQuery = Boolean(normalizedQuery)
  const effectiveLanguage =
    options.sourceLanguage === 'auto'
      ? hasQuery
        ? detectLanguage(query, normalizedQuery, options.index)
        : 'fr'
      : options.sourceLanguage

  if (!hasQuery) {
    return { results: [], effectiveLanguage }
  }

  const entryMap = new Map(options.entries.map((entry) => [entry.id, entry]))
  const seenVariantScores = new Map<string, number>()

  for (const { normalized, hits } of options.index.keys) {
    const matchScore = evaluateMatch(normalizedQuery, normalized)
    if (!matchScore) continue

    for (const hit of hits) {
      if (hit.lang !== effectiveLanguage) continue
      const key = buildVariantKey(hit)
      const existingScore = seenVariantScores.get(key) ?? 0
      if (matchScore > existingScore) {
        seenVariantScores.set(key, matchScore)
      }
    }
  }

  const results = new Map<string, SearchResult>()

  for (const [key, score] of seenVariantScores.entries()) {
    const [entryId, langCode, variantIndexStr] = key.split('|')
    const entry = entryMap.get(entryId)
    if (!entry) continue
    const lang = langCode as LanguageCode
    const variantIndex = Number.parseInt(variantIndexStr, 10)
    const variant = entry.terms[lang]?.[variantIndex]
    if (!variant) continue

    const match: SearchMatch = {
      lang,
      variantIndex,
      score,
      text: variant.text,
    }

    const existing = results.get(entry.id)
    if (existing) {
      existing.matches.push(match)
      if (score > existing.primaryMatch.score) {
        existing.primaryMatch = match
      }
      existing.score = Math.max(existing.score, score)
    } else {
      results.set(entry.id, {
        entry,
        matches: [match],
        primaryMatch: match,
        score,
      })
    }
  }

  const sortedResults = Array.from(results.values()).sort((a, b) => {
    if (b.score !== a.score) return b.score - a.score
    if (b.matches.length !== a.matches.length) return b.matches.length - a.matches.length
    return a.entry.meta.category.localeCompare(b.entry.meta.category, 'fr')
  })

  return { results: sortedResults, effectiveLanguage }
}

function evaluateMatch(query: string, candidate: string): number {
  if (!candidate) return 0
  if (candidate === query) return MATCH_WEIGHTS.exact
  if (candidate.startsWith(query)) return MATCH_WEIGHTS.startsWith
  if (candidate.includes(query)) return MATCH_WEIGHTS.includes
  return 0
}

function buildVariantKey(hit: SearchHit): string {
  return `${hit.entryId}|${hit.lang}|${hit.variantIndex}`
}

export function detectLanguage(query: string, normalizedQuery: string, index: SearchIndex): LanguageCode {
  if (containsCyrillic(query)) {
    return 'ru'
  }

  const scoreByLanguage = new Map<LanguageCode, number>()

  for (const { normalized, hits } of index.keys) {
    const score = evaluateMatch(normalizedQuery, normalized)
    if (!score) continue
    for (const hit of hits) {
      const current = scoreByLanguage.get(hit.lang) ?? 0
      scoreByLanguage.set(hit.lang, current + score)
    }
  }

  if (!scoreByLanguage.size) {
    return 'fr'
  }

  let bestLanguage: LanguageCode = 'fr'
  let bestScore = 0
  for (const [lang, score] of scoreByLanguage.entries()) {
    if (score > bestScore) {
      bestLanguage = lang
      bestScore = score
    }
  }

  return bestLanguage
}
