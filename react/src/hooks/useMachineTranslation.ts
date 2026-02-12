import { useEffect, useState } from 'react'
import type { LanguageCode } from '../types'
import { isTranslationConfigured, translateText } from '../services/translation'

type Status = 'idle' | 'loading' | 'success' | 'error'

interface TranslationState {
  status: Status
  text: string | null
  error: string | null
}

const defaultState: TranslationState = {
  status: 'idle',
  text: null,
  error: null,
}

export function useMachineTranslation({
  text,
  sourceLanguage,
  targetLanguage,
}: {
  text: string | null
  sourceLanguage: LanguageCode
  targetLanguage: LanguageCode
}): TranslationState {
  const [state, setState] = useState<TranslationState>(defaultState)

  useEffect(() => {
    if (!text || sourceLanguage === targetLanguage || !isTranslationConfigured) {
      setState(defaultState)
      return
    }

    let cancelled = false
    setState((prev) => ({ ...prev, status: 'loading', error: null }))

    translateText({ text, source: sourceLanguage, target: targetLanguage })
      .then((translation) => {
        if (cancelled) return
        setState({ status: 'success', text: translation, error: null })
      })
      .catch((error: Error) => {
        if (cancelled) return
        setState({ status: 'error', text: null, error: error.message })
      })

    return () => {
      cancelled = true
    }
  }, [text, sourceLanguage, targetLanguage])

  return state
}
