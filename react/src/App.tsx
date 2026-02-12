import { useEffect, useMemo, useState } from 'react'
import { entries } from './data'
import type { LanguageCode, LanguageInput } from './types'
import { LANGUAGES } from './types'
import { buildIndex, searchEntries } from './utils/search'
import { SearchBar } from './components/SearchBar'
import { LanguageInputSelector } from './components/LanguageInputSelector'
import { LanguageOutputSelector } from './components/LanguageOutputSelector'
import { ResultsList } from './components/ResultsList'
import { EntryDetails } from './components/EntryDetails'
import { VariantChips } from './components/VariantChips'
import { HistoryPanel, type HistoryEntry } from './components/HistoryPanel'
import { FileTranslator } from './components/FileTranslator'

const ALL_LANGUAGE_CODES = LANGUAGES.map((lang) => lang.code)
const LOGO_SRC = `${import.meta.env.BASE_URL}logo-verba.png`
const HISTORY_STORAGE_KEY = 'verba-search-history'
const HISTORY_LIMIT = 12

const createDefaultOutputs = (_source: LanguageCode) => new Set<LanguageCode>()

function App() {
  const [query, setQuery] = useState('')
  const [sourceLanguage, setSourceLanguage] = useState<LanguageInput>('auto')
  const [selectedOutputs, setSelectedOutputs] = useState<Set<LanguageCode>>(() => createDefaultOutputs('fr'))
  const [activeEntryId, setActiveEntryId] = useState<string | null>(null)
  const [history, setHistory] = useState<HistoryEntry[]>([])
  const [isHistoryOpen, setIsHistoryOpen] = useState(false)
  const [isFilePanelOpen, setIsFilePanelOpen] = useState(false)

  const index = useMemo(() => buildIndex(entries), [])

  const { results, effectiveLanguage } = useMemo(
    () => searchEntries(query, { entries, index, sourceLanguage }),
    [query, index, sourceLanguage],
  )

  useEffect(() => {
    if (!results.length) {
      setActiveEntryId(null)
      return
    }
    if (!activeEntryId || !results.some((result) => result.entry.id === activeEntryId)) {
      setActiveEntryId(results[0].entry.id)
    }
  }, [results, activeEntryId])

  const activeEntry = results.find((result) => result.entry.id === activeEntryId)?.entry ?? null

  useEffect(() => {
    if (typeof window === 'undefined') {
      return
    }
    try {
      const stored = window.localStorage.getItem(HISTORY_STORAGE_KEY)
      if (!stored) {
        return
      }
      const parsed = JSON.parse(stored) as HistoryEntry[]
      if (!Array.isArray(parsed)) {
        return
      }
      const valid = parsed.filter(
        (entry): entry is HistoryEntry =>
          Boolean(
            entry &&
              typeof entry.id === 'string' &&
              typeof entry.text === 'string' &&
              typeof entry.timestamp === 'number' &&
              ALL_LANGUAGE_CODES.includes(entry.language),
          ),
      )
      if (valid.length) {
        setHistory(valid.slice(0, HISTORY_LIMIT))
      }
    } catch {
      // ignore invalid storage
    }
  }, [])

  useEffect(() => {
    if (typeof window === 'undefined') {
      return
    }
    window.localStorage.setItem(HISTORY_STORAGE_KEY, JSON.stringify(history))
  }, [history])

  useEffect(() => {
    const trimmed = query.trim()
    if (!trimmed || !results.length) {
      return
    }
    setHistory((current) => {
      if (current[0]?.text === trimmed && current[0]?.language === effectiveLanguage) {
        return current
      }
      const timestamp = Date.now()
      const updated: HistoryEntry = {
        id: `${timestamp}-${trimmed}`,
        text: trimmed,
        language: effectiveLanguage,
        timestamp,
      }
      const filtered = current.filter((entry) => !(entry.text === trimmed && entry.language === effectiveLanguage))
      return [updated, ...filtered].slice(0, HISTORY_LIMIT)
    })
  }, [query, results, effectiveLanguage])

  const handleVariantSelection = ({ text, language }: { text: string; language: LanguageCode }) => {
    setQuery(text)
    setSourceLanguage(language)
  }

  const handleToggleOutput = (language: LanguageCode) => {
    setSelectedOutputs((current) => {
      const next = new Set(current)
      if (next.has(language)) {
        next.delete(language)
      } else {
        next.add(language)
      }
      return next
    })
  }

  const handleSelectAllOutputs = () => {
    setSelectedOutputs(new Set(ALL_LANGUAGE_CODES))
  }

  const handleHistorySelect = (entry: HistoryEntry) => {
    setQuery(entry.text)
    setSourceLanguage(entry.language)
    setIsHistoryOpen(false)
  }

  const handleClearHistory = () => {
    setHistory([])
    if (typeof window !== 'undefined') {
      window.localStorage.removeItem(HISTORY_STORAGE_KEY)
    }
  }

  const outputLanguages = Array.from(selectedOutputs)
  const quickVariantLanguage = activeEntry
    ? outputLanguages.find((lang) => {
        if (lang === effectiveLanguage) return false
        const variants = activeEntry.terms[lang]
        if (!variants || variants.length <= 1) return false
        return true
      })
    : undefined
  const quickVariants =
    quickVariantLanguage && activeEntry?.terms[quickVariantLanguage]
      ? activeEntry.terms[quickVariantLanguage]?.slice(1)
      : []

  return (
    <div className="min-h-screen pb-16">
      <div className="mx-auto flex max-w-7xl flex-col gap-6 px-4 py-10 sm:px-6 lg:px-8">
        <header className="rounded-3xl border border-white/40 bg-gradient-to-br from-white/90 via-white/80 to-[#fff3e6] p-6 shadow-[0_30px_80px_rgba(15,23,42,0.08)] backdrop-blur">
          <div className="mb-6 flex items-center gap-4">
            <img src={LOGO_SRC} alt="Verba" className="h-16 w-16 rounded-2xl border border-white/70 object-cover shadow-lg" />
            <div>
              <p className="text-2xl font-semibold text-ink-900">Verba</p>
              <p className="text-sm text-ink-500">Révision multilingue pivot conceptuel</p>
            </div>
          </div>
          <div className="flex flex-col gap-4 lg:flex-row lg:items-center">
            <div className="flex-1">
              <SearchBar value={query} onChange={setQuery} />
            </div>
            <div className="flex flex-col gap-4 lg:w-96">
              <LanguageInputSelector
                value={sourceLanguage}
                onChange={setSourceLanguage}
                effectiveLanguage={effectiveLanguage}
              />
            </div>
          </div>
          <div className="mt-6">
            <LanguageOutputSelector
              selected={selectedOutputs}
              onToggle={handleToggleOutput}
              onSelectAll={handleSelectAllOutputs}
            />
          </div>
          <div className="mt-4 flex justify-end">
            <button
              type="button"
              onClick={() => setIsFilePanelOpen((prev) => !prev)}
              className="rounded-full border border-ink-200 px-3 py-1 text-xs font-semibold text-ink-600 transition hover:border-ink-400 hover:text-ink-900"
            >
              {isFilePanelOpen ? 'Masquer la traduction de fichier' : 'Traduire un fichier'}
            </button>
          </div>
          {isFilePanelOpen ? (
            <div className="mt-4">
              <FileTranslator onClose={() => setIsFilePanelOpen(false)} />
            </div>
          ) : null}
        </header>
        <main className="grid gap-6 lg:grid-cols-[380px_1fr] lg:items-start">
          <section
            aria-label="Résultats"
            className="space-y-4 rounded-3xl border border-white/40 bg-white/85 p-5 shadow-2xl backdrop-blur"
          >
            <div className="flex justify-end">
              <button
                type="button"
                onClick={() => setIsHistoryOpen((prev) => !prev)}
                className="rounded-full border border-ink-200 px-3 py-1 text-xs font-semibold text-ink-600 transition hover:border-ink-400 hover:text-ink-900"
              >
                {isHistoryOpen ? 'Masquer l’historique' : 'Voir l’historique'}
              </button>
            </div>
            {isHistoryOpen ? (
              <HistoryPanel entries={history} onSelect={handleHistorySelect} onClear={handleClearHistory} />
            ) : null}
            <ResultsList
              results={results}
              activeEntryId={activeEntryId}
              onSelectEntry={setActiveEntryId}
              query={query}
              matchedLanguage={effectiveLanguage}
              displayLanguages={outputLanguages}
              onVariantClick={handleVariantSelection}
            />
            {activeEntry && quickVariantLanguage && quickVariants.length ? (
              <div className="rounded-2xl border border-white/70 bg-gradient-to-br from-[#0059ff0d] via-white to-[#ff7b000d] p-4 text-sm text-ink-600 shadow-md">
                <p className="font-semibold text-ink-900">Variantes rapides</p>
                <p className="text-xs text-ink-500">Cliquez pour relancer une recherche immédiate.</p>
                <div className="mt-3">
                  <VariantChips language={quickVariantLanguage} variants={quickVariants} onSelect={handleVariantSelection} />
                </div>
              </div>
            ) : null}
          </section>
          <section aria-label="Détails">
            <EntryDetails entry={activeEntry} sourceLanguage={effectiveLanguage} outputLanguages={outputLanguages} />
          </section>
        </main>
      </div>
    </div>
  )
}

export default App
