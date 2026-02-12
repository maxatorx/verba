import { useState } from 'react'
import type { LanguageCode } from '../types'
import { LANGUAGES } from '../types'
import { isTranslationConfigured, translateText } from '../services/translation'

interface FileTranslatorProps {
  onClose: () => void
}

type Status = 'idle' | 'loading' | 'success' | 'error'

export function FileTranslator({ onClose }: FileTranslatorProps) {
  const [sourceLanguage, setSourceLanguage] = useState<LanguageCode>('fr')
  const [targetLanguage, setTargetLanguage] = useState<LanguageCode>('en')
  const [fileName, setFileName] = useState<string | null>(null)
  const [fileContent, setFileContent] = useState<string>('')
  const [result, setResult] = useState<string>('')
  const [status, setStatus] = useState<Status>('idle')
  const [error, setError] = useState<string | null>(null)

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (!file) {
      setFileName(null)
      setFileContent('')
      return
    }
    const reader = new FileReader()
    reader.onload = () => {
      const text = typeof reader.result === 'string' ? reader.result : ''
      setFileContent(text)
      setFileName(file.name)
      setResult('')
      setStatus('idle')
      setError(null)
    }
    reader.onerror = () => {
      setError("Impossible de lire ce fichier.")
      setFileContent('')
      setFileName(null)
    }
    reader.readAsText(file)
  }

  const handleTranslate = async () => {
    if (!fileContent.trim()) {
      setError('Choisissez un fichier texte à traduire.')
      return
    }
    if (sourceLanguage === targetLanguage) {
      setError('Choisissez deux langues différentes.')
      return
    }
    try {
      setStatus('loading')
      setError(null)
      const translation = await translateText({
        text: fileContent,
        source: sourceLanguage,
        target: targetLanguage,
      })
      setResult(translation)
      setStatus('success')
    } catch (err) {
      setStatus('error')
      setResult('')
      setError(err instanceof Error ? err.message : 'Erreur inconnue.')
    }
  }

  return (
    <div className="rounded-2xl border border-white/70 bg-gradient-to-br from-white via-[#f2f7ff] to-white p-4 text-sm text-ink-700 shadow-lg">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-base font-semibold text-ink-900">Traduire un fichier</p>
          <p className="text-xs text-ink-500">Chargement local (rien n’est envoyé sans traduction).</p>
        </div>
        <button
          type="button"
          onClick={onClose}
          className="rounded-full border border-ink-200 px-3 py-1 text-xs font-semibold text-ink-600 transition hover:border-ink-400 hover:text-ink-900"
        >
          Fermer
        </button>
      </div>
      {!isTranslationConfigured ? (
        <p className="mt-3 text-xs text-rose-600">
          Service inactif : définissez <code>VITE_TRANSLATE_URL</code> pour activer la traduction automatique.
        </p>
      ) : (
        <>
          <div className="mt-3 grid gap-3 sm:grid-cols-2">
            <label className="flex flex-col gap-1 text-xs font-semibold text-ink-600">
              Langue source
              <select
                value={sourceLanguage}
                onChange={(event) => setSourceLanguage(event.target.value as LanguageCode)}
                className="rounded-xl border border-ink-200 bg-white px-3 py-2 text-sm text-ink-900 shadow-sm focus:border-[#0059ff] focus:ring-2 focus:ring-[#0059ff33]"
              >
                {LANGUAGES.map((lang) => (
                  <option key={lang.code} value={lang.code}>
                    {lang.label}
                  </option>
                ))}
              </select>
            </label>
            <label className="flex flex-col gap-1 text-xs font-semibold text-ink-600">
              Langue cible
              <select
                value={targetLanguage}
                onChange={(event) => setTargetLanguage(event.target.value as LanguageCode)}
                className="rounded-xl border border-ink-200 bg-white px-3 py-2 text-sm text-ink-900 shadow-sm focus:border-[#ff007a] focus:ring-2 focus:ring-[#ff007a33]"
              >
                {LANGUAGES.map((lang) => (
                  <option key={lang.code} value={lang.code}>
                    {lang.label}
                  </option>
                ))}
              </select>
            </label>
          </div>
          <div className="mt-3">
            <label className="flex flex-col gap-1 text-xs font-semibold text-ink-600">
              Fichier texte
              <input
                type="file"
                accept=".txt,.md,.json,.csv"
                onChange={handleFileChange}
                className="rounded-xl border border-dashed border-ink-200 bg-white px-3 py-2 text-sm text-ink-900 shadow-sm focus:border-[#ff7b00] focus:ring-2 focus:ring-[#ff7b0033]"
              />
            </label>
            {fileName ? <p className="mt-2 text-xs text-ink-500">Fichier sélectionné : {fileName}</p> : null}
          </div>
          <div className="mt-4 flex items-center gap-3">
            <button
              type="button"
              onClick={handleTranslate}
              disabled={status === 'loading' || !fileContent || !isTranslationConfigured}
              className="rounded-full bg-black px-4 py-2 text-sm font-semibold text-white shadow transition hover:bg-[#111] disabled:cursor-not-allowed disabled:bg-[#111]/40 disabled:text-white/60"
            >
              {status === 'loading' ? 'Traduction en cours…' : 'Traduire'}
            </button>
            {error ? <p className="text-xs text-rose-600">{error}</p> : null}
          </div>
          {result ? (
            <div className="mt-4 rounded-xl border border-white/80 bg-white/95 p-3 shadow-inner">
              <p className="text-xs font-semibold uppercase tracking-wide text-ink-400">Résultat</p>
              <textarea
                readOnly
                value={result}
                className="mt-2 h-48 w-full resize-none rounded-lg border border-ink-100 bg-ink-50/30 p-2 text-sm text-ink-800"
              />
            </div>
          ) : null}
        </>
      )}
    </div>
  )
}
