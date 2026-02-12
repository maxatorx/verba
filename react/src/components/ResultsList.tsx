import type { SearchResult } from '../utils/search'
import type { LanguageCode, Variant } from '../types'
import { LANGUAGE_LABELS } from '../types'
import { VariantChips } from './VariantChips'
import { romanizeText } from '../utils/transliterate'
import { useMachineTranslation } from '../hooks/useMachineTranslation'

interface ResultsListProps {
  results: SearchResult[]
  activeEntryId: string | null
  onSelectEntry: (entryId: string) => void
  query: string
  matchedLanguage: LanguageCode
  displayLanguages: LanguageCode[]
  onVariantClick: (payload: { text: string; language: LanguageCode }) => void
}

export function ResultsList({
  results,
  activeEntryId,
  onSelectEntry,
  query,
  matchedLanguage,
  displayLanguages,
  onVariantClick,
}: ResultsListProps) {
  if (!query.trim()) {
    return (
      <div className="rounded-2xl border border-dashed border-white/60 bg-gradient-to-r from-[#0059ff]/15 via-white/80 to-[#ff7b00]/15 p-6 text-sm text-ink-600 shadow">
        Saisissez un mot ou une expression en n&apos;importe quelle langue pour explorer le corpus Verba.
      </div>
    )
  }

  if (!results.length) {
    return (
      <div className="rounded-2xl border border-white/60 bg-gradient-to-r from-[#ff007a]/15 via-white/85 to-[#ff7b00]/15 p-6 text-sm text-ink-600 shadow">
        Aucun résultat pour « {query} » en{' '}
        {LANGUAGE_LABELS[matchedLanguage]?.label.toLowerCase() ?? 'langue sélectionnée'}.
      </div>
    )
  }

  return (
    <ul className="flex flex-col gap-3">
      {results.map((result) => (
        <ResultCard
          key={result.entry.id}
          result={result}
          activeEntryId={activeEntryId}
          matchedLanguage={matchedLanguage}
          displayLanguages={displayLanguages}
          onSelectEntry={onSelectEntry}
          onVariantClick={onVariantClick}
        />
      ))}
    </ul>
  )
}

function ResultCard({
  result,
  activeEntryId,
  matchedLanguage,
  displayLanguages,
  onSelectEntry,
  onVariantClick,
}: {
  result: SearchResult
  activeEntryId: string | null
  matchedLanguage: LanguageCode
  displayLanguages: LanguageCode[]
  onSelectEntry: (entryId: string) => void
  onVariantClick: (payload: { text: string; language: LanguageCode }) => void
}) {
  const isActive = result.entry.id === activeEntryId
  const translationLanguages = displayLanguages.filter((lang) => lang !== matchedLanguage)
  const headlineLanguage =
    translationLanguages.find((lang) => (result.entry.terms[lang]?.length ?? 0) > 0) ??
    translationLanguages[0] ??
    matchedLanguage

  if (!headlineLanguage) {
    return null
  }

  const datasetVariants = (result.entry.terms[headlineLanguage] ?? []) as Variant[]
  const baseText =
    result.entry.terms[matchedLanguage]?.[0]?.text ?? result.entry.terms.fr?.[0]?.text ?? datasetVariants[0]?.text ?? ''
  const canTranslate = headlineLanguage !== matchedLanguage
  const needsMachineTranslation = canTranslate && !datasetVariants.length && Boolean(baseText)
  const { status, text: machineTranslation, error } = useMachineTranslation({
    text: needsMachineTranslation ? baseText : null,
    sourceLanguage: matchedLanguage,
    targetLanguage: headlineLanguage,
  })

  const displayText =
    datasetVariants[0]?.text ??
    (canTranslate ? machineTranslation : baseText) ??
    'Traduction en attente...'
  const romanized = romanizeText(displayText, headlineLanguage)

  const handleKeyDown = (event: React.KeyboardEvent<HTMLDivElement>) => {
    if (event.key === 'Enter' || event.key === ' ') {
      onSelectEntry(result.entry.id)
    }
  }

  return (
    <li>
      <div
        role="button"
        tabIndex={0}
        onClick={() => onSelectEntry(result.entry.id)}
        onKeyDown={handleKeyDown}
        className={`w-full rounded-2xl border bg-gradient-to-br p-4 text-left shadow-lg transition ${
          isActive
            ? 'border-transparent from-[#0059ff0d] via-white to-[#ff7b000d] ring-4 ring-[rgba(255,0,122,0.15)]'
            : 'border-transparent from-white via-[#f7f0ff] to-white hover:shadow-xl'
        }`}
      >
        <div className="flex items-center justify-between text-xs font-semibold uppercase tracking-wide text-ink-400">
          <span>{result.entry.meta.category}</span>
          <span className="text-ink-500">{LANGUAGE_LABELS[headlineLanguage]?.label ?? headlineLanguage.toUpperCase()}</span>
        </div>
        <h3 className="mt-2 text-lg font-semibold text-ink-900">{displayText}</h3>
        {romanized ? <p className="text-sm text-ink-400">{romanized}</p> : null}
        <p className="text-sm text-ink-500">
          {result.entry.meta.type} · registre {result.entry.meta.register}
        </p>
        <div className="mt-3">
          {datasetVariants.length ? (
            <VariantChips language={headlineLanguage} variants={datasetVariants} onSelect={onVariantClick} />
          ) : canTranslate ? (
            <MachineTranslationStatus status={status} error={error} />
          ) : (
            <p className="text-xs text-ink-400">Aucune variante disponible dans cette langue.</p>
          )}
        </div>
      </div>
    </li>
  )
}

function MachineTranslationStatus({ status, error }: { status: string; error: string | null }) {
  if (status === 'loading') {
    return <p className="text-xs text-ink-500">Traduction automatique…</p>
  }
  if (status === 'error') {
    return <p className="text-xs text-rose-600">Erreur de traduction : {error}</p>
  }
  if (status === 'success') {
    return <p className="text-xs text-ink-400">Traduction générée automatiquement.</p>
  }
  return (
    <p className="text-xs text-ink-400">
      Traduction automatique inactive (définissez <code>VITE_TRANSLATE_URL</code> pour activer ce service).
    </p>
  )
}
