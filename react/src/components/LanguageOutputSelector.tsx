import type { LanguageCode } from '../types'
import { LANGUAGES } from '../types'

interface LanguageOutputSelectorProps {
  selected: Set<LanguageCode>
  onToggle: (language: LanguageCode) => void
  onSelectAll: () => void
}

export function LanguageOutputSelector({ selected, onToggle, onSelectAll }: LanguageOutputSelectorProps) {
  const allSelected = selected.size === LANGUAGES.length

  return (
    <div className="flex flex-col gap-2 text-sm font-medium text-ink-600">
      Langues de sortie
      <div className="flex flex-wrap gap-2">
        <button
          type="button"
          className={`rounded-full border px-4 py-1.5 text-sm font-semibold transition ${
            allSelected
              ? 'border-transparent bg-[#111827] text-white shadow-lg shadow-[rgba(0,0,0,0.2)]'
              : 'border border-[#e5e7eb] bg-white/90 text-ink-700 shadow-sm hover:bg-white'
          }`}
          onClick={onSelectAll}
        >
          Tout afficher
        </button>
        {LANGUAGES.map((language) => {
          const isActive = selected.has(language.code)
          return (
            <button
              type="button"
              key={language.code}
              className={`rounded-full border px-4 py-1.5 text-sm font-semibold transition ${
                isActive
                  ? 'border-transparent bg-[#1f2937] text-white shadow-lg shadow-[rgba(0,0,0,0.25)]'
                  : 'border border-[#e5e7eb] bg-white/90 text-ink-700 shadow-sm hover:bg-white'
              }`}
              onClick={() => onToggle(language.code)}
            >
              {language.label}
            </button>
          )
        })}
      </div>
    </div>
  )
}
