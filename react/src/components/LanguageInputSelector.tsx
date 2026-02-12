import type { LanguageCode, LanguageInput } from '../types'
import { LANGUAGES } from '../types'

interface LanguageInputSelectorProps {
  value: LanguageInput
  onChange: (value: LanguageInput) => void
  effectiveLanguage: LanguageCode
}

export function LanguageInputSelector({ value, onChange, effectiveLanguage }: LanguageInputSelectorProps) {
  const effectiveLabel = LANGUAGES.find((lang) => lang.code === effectiveLanguage)?.label ?? 'Français'
  const isAuto = value === 'auto'
  const description = isAuto
    ? `Détection automatique : ${effectiveLabel}`
    : LANGUAGES.find((lang) => lang.code === value)?.label
  const selectValue = isAuto ? effectiveLanguage : value

  return (
    <label className="flex flex-col gap-1 text-sm font-medium text-ink-600">
      Langue de saisie
      <div className="relative">
        <select
          className="w-full cursor-pointer rounded-2xl border border-transparent bg-white/85 px-4 py-2.5 text-base font-semibold text-ink-900 shadow-lg shadow-[rgba(91,52,255,0.15)] outline-none transition focus:border-transparent focus:ring-4 focus:ring-[rgba(0,89,255,0.25)]"
          value={selectValue}
          onChange={(event) => onChange(event.target.value as LanguageInput)}
        >
          <option value="auto">Auto (détection)</option>
          {LANGUAGES.map((language) => (
            <option key={language.code} value={language.code}>
              {language.label}
            </option>
          ))}
        </select>
        <span className="pointer-events-none absolute inset-y-0 right-3 flex items-center text-ink-400">
          <svg aria-hidden="true" viewBox="0 0 20 20" className="h-4 w-4">
            <path d="M6 8l4 4 4-4" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
          </svg>
        </span>
      </div>
      <span className="text-xs text-ink-500">{description}</span>
    </label>
  )
}
