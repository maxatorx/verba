import { describe, expect, it } from 'vitest'
import { containsCyrillic, normalizeText } from '../normalize'

describe('normalizeText', () => {
  it('removes accents, punctuation and extra spaces', () => {
    expect(normalizeText('  Héllo,  Wôrld!  ')).toBe('hello world')
  })

  it('keeps numbers and letters intact', () => {
    expect(normalizeText('Plan 2025/2026')).toBe('plan 2025 2026')
  })
})

describe('containsCyrillic', () => {
  it('detects Cyrillic characters', () => {
    expect(containsCyrillic('привет')).toBe(true)
    expect(containsCyrillic('bonjour')).toBe(false)
  })
})
