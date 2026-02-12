import { describe, expect, it } from 'vitest'
import { entries } from '../../data'
import { buildIndex, searchEntries } from '../search'

const index = buildIndex(entries)

describe('buildIndex', () => {
  it('indexes every normalized variant', () => {
    const normalizedKey = 'mucho gusto'
    expect(index.lookup.get(normalizedKey)).toBeDefined()
  })
})

describe('searchEntries', () => {
  it('finds the Spanish concept when searching from French', () => {
    const { results } = searchEntries('Enchanté', { entries, index, sourceLanguage: 'fr' })
    expect(results[0]?.entry.id).toBe('salutations-mucho-gusto')
    expect(results[0]?.entry.terms.es?.length).toBeGreaterThan(0)
  })

  it('finds the French translation when searching from Spanish', () => {
    const { results } = searchEntries('Mucho gusto', { entries, index, sourceLanguage: 'es' })
    expect(results[0]?.entry.terms.fr?.[0]?.text).toContain('Enchanté')
  })

  it('respects a manual language override', () => {
    const { results, effectiveLanguage } = searchEntries('Mucho gusto', {
      entries,
      index,
      sourceLanguage: 'fr',
    })
    expect(effectiveLanguage).toBe('fr')
    expect(results.every((result) => result.matches.every((match) => match.lang === 'fr'))).toBe(true)
  })

  it('defaults auto detection to French when query is empty', () => {
    const { results, effectiveLanguage } = searchEntries('   ', {
      entries,
      index,
      sourceLanguage: 'auto',
    })
    expect(effectiveLanguage).toBe('fr')
    expect(results.length).toBe(0)
  })
})
