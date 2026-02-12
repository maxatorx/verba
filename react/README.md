# Verba

Application de révision et de traduction multilingue centrée sur un modèle conceptuel (un sens = plusieurs langues). L’interface repose sur React, Vite, TypeScript strict et Tailwind CSS, et fonctionne exclusivement avec des données locales.

## Installation & scripts

```bash
npm install          # installe les dépendances
npm run dev          # lance l’application en mode développement (http://localhost:5173)
npm run build        # génère la version de production
npm run preview      # prévisualise la build
npm run test         # exécute les tests Vitest (normalisation + moteur de recherche)
```

## Organisation du code

- `src/data/dataset.json` : dataset pivot par concept (français + espagnol obligatoires, autres langues optionnelles).
- `src/data/index.ts` / `datasetLoader.ts` : import/validation/export du JSON et utilitaires `importDatasetFromString` & `exportDataset`.
- `src/types` : types partagés (`Entry`, `Variant`, codes langue, registres…).
- `src/utils/normalize.ts` : normalisation accent/ponctuation, détection cyrillique.
- `src/utils/search.ts` : construction de l’index inversé global, détection automatique de langue, recherche (exact > startsWith > includes).
- `src/components` : `SearchBar`, sélecteurs de langues, liste de résultats, panneau de détail, `VariantChips`, `SpeakButton` (Web Speech API).
- `scripts/build_dataset.py` : permet de régénérer `dataset.json` à partir d’une définition Python lisible.
- Traductions automatiques : `src/services/translation.ts` + `src/hooks/useMachineTranslation.ts` interrogent LibreTranslate lorsque le dataset ne contient pas encore une langue. L’URL peut être personnalisée via `VITE_TRANSLATE_URL`.

### Traductions automatiques / API

- **Backend Laravel requis :** l’API de traduction est exposée par Laravel sur `/api/v1/translate`.
- **Dev local :** lancez Laravel sur `http://localhost:8000` puis créez `.env.local` côté React :
  ```
  VITE_API_BASE_URL=http://localhost:8000
  ```
- **Désactiver complètement le service :** définissez `VITE_TRANSLATE_URL=` (valeur vide) pour rester 100 % offline.

## Modèle de données

Chaque entrée décrit un concept unique :

```ts
Entry {
  id: string
  meta: {
    category: string
    type: 'mot' | 'expression' | 'phrase'
    register: 'neutre' | 'familier' | 'argot' | 'soutenu'
    tags?: string[]
  }
  terms: {
    [lang in 'fr' | 'en' | 'es' | 'it' | 'pt' | 'ru']?: Variant[]
  }
}

Variant {
  text: string
  usage: string
  exampleTarget: string // phrase dans la langue cible
  exampleFr: string     // traduction française de l’exemple
  registerOverride?: Register
  notes?: string
}
```

Exigences respectées :

- Toutes les fiches contiennent obligatoirement le français + au moins une variante espagnole.
- Les variantes indiquées avec `/` dans la source sont séparées pour rester cliquables individuellement.
- `dataset.json` est validé à l’import (structures requises, registres connus, exemples présents).
- Les fonctions `importDatasetFromString`/`exportDataset` offrent déjà la base pour l’import/export JSON futur.

## Ajouter une langue ou une entrée

1. Modifier `scripts/build_dataset.py` (plus lisible) puis exécuter `python3 scripts/build_dataset.py` pour reconstruire `src/data/dataset.json`.  
   _Ou_ éditer directement `dataset.json` en respectant la structure ci-dessus.
2. Ajouter les variantes nécessaires pour la nouvelle langue (dans `terms.<code>`).  
   - Pour une nouvelle langue globale : compléter `LANGUAGES` dans `src/types/language.ts` (label + code BCP‑47 pour la synthèse vocale).
3. Lancer `npm run test` pour vérifier la normalisation et l’index.

L’index se régénère automatiquement au chargement, aucune étape supplémentaire n’est requise.

## Import / export programmatiques

- `importDatasetFromString(json: string)` → `Entry[]` (validation de structure, métadonnées et variantes).
- `exportDataset(entries: Entry[])` → string JSON formaté (prêt pour l’export UI).

Ces utilitaires sont exposés via `src/data/index.ts` et peuvent être branchés à une future interface d’import/export sans modifier le cœur applicatif.
