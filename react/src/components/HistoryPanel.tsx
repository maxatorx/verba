import type { LanguageCode } from '../types'
import { LANGUAGE_LABELS } from '../types'

export type HistoryEntry = {
  id: string
  text: string
  language: LanguageCode
  timestamp: number
}

interface HistoryPanelProps {
  entries: HistoryEntry[]
  onSelect: (entry: HistoryEntry) => void
  onClear: () => void
}

export function HistoryPanel({ entries, onSelect, onClear }: HistoryPanelProps) {
  return (
    <div className="rounded-2xl border border-white/70 bg-gradient-to-br from-white via-[#f7f0ff] to-white p-4 shadow">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-semibold text-ink-900">Historique</p>
          <p className="text-xs text-ink-500">Cliquer relance la recherche correspondante.</p>
        </div>
        <button
          type="button"
          onClick={onClear}
          className="rounded-full border border-ink-200 px-3 py-1 text-xs font-semibold text-ink-600 transition hover:border-ink-400 hover:text-ink-900"
        >
          Effacer
        </button>
      </div>
      {entries.length ? (
        <ul className="mt-3 space-y-2">
          {entries.map((entry) => (
            <li key={entry.id}>
              <button
                type="button"
                onClick={() => onSelect(entry)}
                className="w-full rounded-xl border border-transparent bg-white/90 px-3 py-2 text-left text-sm text-ink-700 shadow hover:border-[#0059ff33]"
              >
                <p className="font-semibold text-ink-900">{entry.text}</p>
                <p className="text-xs text-ink-500">
                  {LANGUAGE_LABELS[entry.language]?.label ?? entry.language.toUpperCase()}
                </p>
              </button>
            </li>
          ))}
        </ul>
      ) : (
        <p className="mt-3 text-xs text-ink-500">Aucune recherche enregistrée pour le moment.</p>
      )}
    </div>
  )
}
