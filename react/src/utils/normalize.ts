const DIACRITICS_REGEX = /\p{M}/gu
const SIMPLE_PUNCTUATION = /[!"#$%&'()*+,./:;<=>?@[\\\]^_`{|}~¡¿«»]/g
const MULTISPACE_REGEX = /\s+/g
const CYRILLIC_REGEX = /\p{Script=Cyrillic}/u

export function normalizeText(value: string): string {
  return value
    .normalize('NFD')
    .replace(DIACRITICS_REGEX, '')
    .toLowerCase()
    .replace(SIMPLE_PUNCTUATION, ' ')
    .trim()
    .replace(MULTISPACE_REGEX, ' ')
}

export function containsCyrillic(value: string): boolean {
  return CYRILLIC_REGEX.test(value)
}
