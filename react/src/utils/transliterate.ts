import type { LanguageCode } from '../types'

const CYRILLIC_REGEX = /[\u0400-\u04FF]/

const RU_MAP: Record<string, string> = {
  а: 'a',
  б: 'b',
  в: 'v',
  г: 'g',
  д: 'd',
  е: 'e',
  ё: 'yo',
  ж: 'zh',
  з: 'z',
  и: 'i',
  й: 'y',
  к: 'k',
  л: 'l',
  м: 'm',
  н: 'n',
  о: 'o',
  п: 'p',
  р: 'r',
  с: 's',
  т: 't',
  у: 'u',
  ф: 'f',
  х: 'kh',
  ц: 'ts',
  ч: 'ch',
  ш: 'sh',
  щ: 'shch',
  ы: 'y',
  э: 'e',
  ю: 'yu',
  я: 'ya',
  ъ: '',
  ь: '',
}

function transliterateRussian(text: string): string {
  return Array.from(text).reduce((acc, char) => {
    const lower = char.toLowerCase()
    const mapped = RU_MAP[lower]
    if (mapped === undefined) {
      return acc + char
    }
    const initial = char === char.toUpperCase() ? mapped.charAt(0).toUpperCase() + mapped.slice(1) : mapped
    return acc + initial
  }, '')
}

export function romanizeText(text: string, language: LanguageCode): string | null {
  if (!text || /^[a-z0-9\s',"?!:.;-]+$/i.test(text)) {
    return null
  }

  if (language === 'ru' && CYRILLIC_REGEX.test(text)) {
    return transliterateRussian(text)
  }

  return null
}
