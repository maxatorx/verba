import type { LanguageCode, Variant } from '../types'
import { romanizeText } from '../utils/transliterate'

interface VariantChipsProps {
  language: LanguageCode
  variants: Variant[]
  onSelect?: (payload: { text: string; language: LanguageCode }) => void
}

export function VariantChips({ language, variants, onSelect }: VariantChipsProps) {
  if (!variants.length) {
    return null
  }

  return (
    <div className="flex flex-wrap gap-2">
      {variants.map((variant, index) => (
        <button
          key={`${variant.text}-${index.toString()}`}
          type="button"
          onClick={() => onSelect?.({ text: variant.text, language })}
          title={romanizeText(variant.text, language) ?? undefined}
          className="rounded-full border border-transparent bg-gradient-to-r from-[#0059ff]/10 via-[#ff007a]/10 to-[#ff7b00]/10 px-3 py-1 text-sm font-medium text-ink-800 shadow hover:from-[#0059ff]/15 hover:via-[#ff007a]/15 hover:to-[#ff7b00]/15"
        >
          {variant.text}
        </button>
      ))}
    </div>
  )
}
