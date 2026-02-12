import rawDataset from './dataset.json'
import type { Entry } from '../types'
import { parseDataset, importDatasetFromString, exportDataset } from './datasetLoader'

export const entries: Entry[] = parseDataset(rawDataset)

export { parseDataset, importDatasetFromString, exportDataset }
