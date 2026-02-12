import { LANGUAGE_LABELS, type LanguageCode } from '../types'

interface SpeakButtonProps {
  text: string
  language: LanguageCode
}

const CAN_SPEAK = typeof window !== 'undefined' && 'speechSynthesis' in window

export function SpeakButton({ text, language }: SpeakButtonProps) {
  const label = LANGUAGE_LABELS[language]?.label ?? language.toUpperCase()

  const handleClick = () => {
    if (!CAN_SPEAK) return
    const utterance = new SpeechSynthesisUtterance(text)
    const preferred = LANGUAGE_LABELS[language]?.voice ?? 'fr-FR'
    const voice = pickVoice(preferred)
    utterance.lang = preferred
    if (voice) {
      utterance.voice = voice
    }
    window.speechSynthesis.cancel()
    window.speechSynthesis.speak(utterance)
  }

  return (
    <button
      type="button"
      onClick={handleClick}
      disabled={!CAN_SPEAK}
      title={CAN_SPEAK ? `Écouter (${label})` : 'Prononciation non supportée'}
      className={`inline-flex items-center gap-1 rounded-full border px-3 py-1 text-sm font-medium transition ${
        CAN_SPEAK
          ? 'border-ink-200 bg-white text-ink-700 hover:border-ink-400 hover:text-ink-900'
          : 'cursor-not-allowed border-ink-100 bg-ink-50 text-ink-400'
      }`}
    >
      <svg viewBox="0 0 24 24" aria-hidden="true" className="h-4 w-4">
        <path
          d="M5 10v4l3.5 2.5V7.5L5 10zm8.5 6a3.5 3.5 0 0 0 0-8m3 10a6.5 6.5 0 0 0 0-12"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      </svg>
      <span>Écouter</span>
    </button>
  )
}

function pickVoice(preferred: string): SpeechSynthesisVoice | null {
  if (!CAN_SPEAK) return null
  const voices = window.speechSynthesis.getVoices()
  if (!voices.length) return null
  const exact = voices.find((voice) => voice.lang === preferred)
  if (exact) return exact
  const prefix = preferred.split('-')[0]
  return voices.find((voice) => voice.lang.startsWith(prefix)) ?? null
}
