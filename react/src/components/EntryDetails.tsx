import type { Entry, LanguageCode, Variant, Register } from '../types'
import { LANGUAGE_LABELS } from '../types'
import { SpeakButton } from './SpeakButton'
import { romanizeText } from '../utils/transliterate'
import { useMachineTranslation } from '../hooks/useMachineTranslation'
import { isTranslationConfigured } from '../services/translation'

interface EntryDetailsProps {
  entry: Entry | null
  sourceLanguage: LanguageCode
  outputLanguages: LanguageCode[]
}

export function EntryDetails({ entry, sourceLanguage, outputLanguages }: EntryDetailsProps) {
  if (!entry) {
    return (
      <div className="rounded-3xl border border-dashed border-white/60 bg-gradient-to-br from-white/85 to-indigo-50/50 p-8 text-sm text-ink-600 shadow">
        Sélectionnez un résultat pour afficher le détail des variantes et les exemples bilingues.
      </div>
    )
  }

  const pivotVariant =
    entry.terms[sourceLanguage]?.[0] ??
    entry.terms.fr?.[0] ??
    Object.values(entry.terms).find((variants) => variants?.length)?.[0] ??
    null

  const pivotText = pivotVariant?.text ?? ''

  const sections: Array<{ language: LanguageCode; title: string }> = outputLanguages.map((language) => ({
    language,
    title: LANGUAGE_LABELS[language]?.label ?? language.toUpperCase(),
  }))

  if (!sections.length) {
    return (
      <article className="rounded-3xl border border-white/60 bg-white/90 p-6 text-sm text-ink-600 shadow-2xl backdrop-blur lg:p-10">
        Aucune traduction disponible dans les langues choisies. Activez-en une autre pour voir cette entrée.
      </article>
    )
  }

  return (
    <article className="rounded-3xl border border-white/60 bg-white/90 p-6 shadow-2xl backdrop-blur lg:p-10">
      <header className="border-b border-white/80 pb-4">
        <p className="text-xs font-semibold uppercase tracking-wide text-ink-400">{entry.meta.category}</p>
        <h2 className="mt-1 text-2xl font-semibold text-ink-900">
          {entry.terms[sourceLanguage]?.[0]?.text ?? entry.terms.fr?.[0]?.text ?? entry.id.replace(/-/g, ' ')}
        </h2>
        <p className="text-sm text-ink-500">
          {entry.meta.type} · registre {entry.meta.register}
        </p>
        {entry.meta.tags?.length ? <p className="text-xs text-ink-400">Tags : {entry.meta.tags.join(', ')}</p> : null}
      </header>
      <div className="mt-6 flex flex-col gap-6">
        {sections.map((section) => (
          <LanguageSection
            key={`${entry.id}-${section.language}`}
            entry={entry}
            section={section}
            sourceLanguage={sourceLanguage}
            pivotText={pivotText}
            pivotVariant={pivotVariant}
          />
        ))}
      </div>
    </article>
  )
}

function LanguageSection({
  entry,
  section,
  sourceLanguage,
  pivotText,
  pivotVariant,
}: {
  entry: Entry
  section: { language: LanguageCode; title: string }
  sourceLanguage: LanguageCode
  pivotText: string
  pivotVariant: Variant | null
}) {
  const variants = entry.terms[section.language] ?? []
  const register = pivotVariant?.registerOverride ?? entry.meta.register

  return (
    <section>
      <div className="mb-3 flex items-baseline justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-ink-400">{section.title}</p>
          <p className="text-sm text-ink-500">{section.language.toUpperCase()}</p>
        </div>
      </div>
      <div className="flex flex-col gap-4">
        {variants.length ? (
          variants.map((variant, index) => (
            <div
              key={`${variant.text}-${index.toString()}`}
              className="rounded-2xl border border-transparent bg-gradient-to-br from-white via-slate-50 to-indigo-50/50 p-4 shadow"
            >
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <h3 className="text-lg font-semibold text-ink-900">{variant.text}</h3>
                  {romanizeText(variant.text, section.language) ? (
                    <p className="text-sm text-ink-400">{romanizeText(variant.text, section.language)}</p>
                  ) : null}
                </div>
                <SpeakButton text={variant.text} language={section.language} />
              </div>
              <p className="text-xs uppercase tracking-wide text-ink-400">
                Registre {variant.registerOverride ?? entry.meta.register}
              </p>
              <p className="mt-2 text-sm text-ink-600">{variant.usage}</p>
              <div className="mt-3 rounded-xl bg-white/80 p-3 text-sm shadow-inner">
                <p className="font-semibold text-ink-900">Exemple</p>
                <p className="text-ink-700">{variant.exampleTarget}</p>
                <p className="text-ink-500">{variant.exampleFr}</p>
              </div>
              {variant.notes ? <p className="mt-2 text-xs text-ink-500">{variant.notes}</p> : null}
            </div>
          ))
        ) : section.language === sourceLanguage ? (
          <div className="rounded-2xl border border-dashed border-white/50 bg-white/80 p-4 text-sm text-ink-600 shadow">
            Aucune variante disponible dans cette langue.
          </div>
        ) : (
          <MachineTranslationBlock
            sourceLanguage={sourceLanguage}
            targetLanguage={section.language}
            text={pivotText}
            usage={pivotVariant?.usage ?? ''}
            exampleTarget={pivotVariant?.exampleTarget ?? ''}
            exampleFr={pivotVariant?.exampleFr ?? ''}
            register={register}
          />
        )}
      </div>
    </section>
  )
}

function MachineTranslationBlock({
  text,
  usage,
  exampleTarget,
  exampleFr,
  register,
  sourceLanguage,
  targetLanguage,
}: {
  text: string
  usage: string
  exampleTarget: string
  exampleFr: string
  register: Register
  sourceLanguage: LanguageCode
  targetLanguage: LanguageCode
}) {
  const sanitizedText = text?.trim() ? text : null
  const sanitizedUsage = usage?.trim() ? usage : null
  const sanitizedExample = exampleTarget?.trim() ? exampleTarget : null

  const { status, text: translation, error } = useMachineTranslation({
    text: sanitizedText,
    sourceLanguage,
    targetLanguage,
  })
  const { text: usageTranslation } = useMachineTranslation({
    text: sanitizedUsage,
    sourceLanguage,
    targetLanguage,
  })
  const { text: exampleTranslation } = useMachineTranslation({
    text: sanitizedExample,
    sourceLanguage,
    targetLanguage,
  })

  const translationTitle = 'Traduction générée automatiquement'
  const hasTranslation = status === 'success' && Boolean(translation)
  const displayText = translation ?? text
  const displayUsage = usageTranslation ?? usage
  const displayExample = exampleTranslation ?? exampleTarget

  return (
    <div className="rounded-2xl border border-dashed border-white/50 bg-gradient-to-br from-white via-[#fdf5ff] to-[#fff7f0] p-4 text-sm text-ink-600 shadow">
      {!isTranslationConfigured && (
        <p className="text-xs text-ink-500">
          {translationTitle} (service désactivé — définissez `VITE_TRANSLATE_URL` pour activer cette fonctionnalité).
        </p>
      )}
      {status === 'loading' && <p>Traduction automatique en cours…</p>}
      {status === 'error' && <p className="text-rose-600">Erreur : {error}</p>}
      {displayText ? (
        <>
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <p className="text-lg font-semibold text-ink-900">{displayText}</p>
              {romanizeText(displayText, targetLanguage) ? (
                <p className="text-xs text-ink-400">{romanizeText(displayText, targetLanguage)}</p>
              ) : null}
            </div>
            {hasTranslation ? <SpeakButton text={displayText} language={targetLanguage} /> : null}
          </div>
          <p className="text-xs uppercase tracking-wide text-ink-400">Registre {register}</p>
          {displayUsage ? <p className="mt-2 text-sm text-ink-600">{displayUsage}</p> : null}
          {(displayExample || exampleFr) && (
            <div className="mt-3 rounded-xl bg-white/80 p-3 text-sm shadow-inner">
              <p className="font-semibold text-ink-900">Exemple</p>
              {displayExample ? <p className="text-ink-700">{displayExample}</p> : null}
              {exampleFr ? <p className="text-ink-500">{exampleFr}</p> : null}
            </div>
          )}
          <p className="mt-3 text-xs text-ink-500">{translationTitle}.</p>
        </>
      ) : (
        <p className="text-xs text-ink-500">{translationTitle} indisponible.</p>
      )}
    </div>
  )
}
