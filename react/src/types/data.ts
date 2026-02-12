import type { LanguageCode } from './language'

export type EntryType = 'mot' | 'expression' | 'phrase'
export type Register = 'neutre' | 'familier' | 'argot' | 'soutenu'

export interface Variant {
  text: string
  usage: string
  exampleTarget: string
  exampleFr: string
  registerOverride?: Register
  notes?: string
}

export interface EntryMeta {
  category: string
  type: EntryType
  register: Register
  tags?: string[]
}

export type TermsByLanguage = Partial<Record<LanguageCode, Variant[]>>

export interface Entry {
  id: string
  meta: EntryMeta
  terms: TermsByLanguage
}
