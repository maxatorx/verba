interface SearchBarProps {
  value: string
  onChange: (value: string) => void
  placeholder?: string
}

export function SearchBar({ value, onChange, placeholder = 'Rechercher dans toutes les langues' }: SearchBarProps) {
  return (
    <label className="relative block text-sm font-semibold text-ink-600">
      <span className="sr-only">Rechercher</span>
      <span className="absolute inset-y-0 left-4 flex items-center text-[#0059ff]">
        <svg viewBox="0 0 24 24" aria-hidden="true" className="h-5 w-5">
          <path
            d="M11 4a7 7 0 1 1 0 14 7 7 0 0 1 0-14zm8.5 15.1-3.2-3.18"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
        </svg>
      </span>
      <input
        type="search"
        className="w-full rounded-2xl border border-transparent bg-white/85 px-12 py-3 text-base font-normal text-ink-900 shadow-lg shadow-[rgba(0,89,255,0.15)] outline-none transition placeholder:text-ink-400 focus:border-transparent focus:ring-4 focus:ring-[rgba(255,0,122,0.2)]"
        placeholder={placeholder}
        value={value}
        onChange={(event) => onChange(event.target.value)}
      />
    </label>
  )
}
