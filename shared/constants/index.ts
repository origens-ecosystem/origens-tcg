export const CARD_CONDITIONS = [
  'Mint',
  'Near Mint',
  'Excellent',
  'Good',
  'Light Played',
  'Played',
  'Poor'
] as const

export const CARD_LANGUAGES = [
  { code: 'en', name: 'English' },
  { code: 'es', name: 'Español' },
  { code: 'fr', name: 'Français' },
  { code: 'de', name: 'Deutsch',
  { code: 'it', name: 'Italiano' },
  { code: 'ja', name: '日本語' },
  { code: 'ko', name: '한국어' },
  { code: 'zh', name: '中文' },
  { code: 'pt', name: 'Português' },
] as const

export const LOCATION_TYPES = [
  'binder',
  'box',
  'sleeve',
  'toploader',
  'display',
  'safe',
  'other'
] as const

export const MOVEMENT_REASONS = [
  'organize',
  'trade',
  'sale',
  'loan',
  'audit',
  'other'
] as const

export const DUPLICATE_POLICIES = [
  'keep_best_condition',
  'keep_first',
  'keep_all',
  'manual'
] as const

export const DUPLICATE_STATUSES = [
  'pending',
  'resolved',
  'ignored'
] as const

export const RESOLUTION_ACTIONS = [
  'merge',
  'keep_separate',
  'move_to_album',
  'trade',
  'sell'
] as const

export const EXPORT_FORMATS = [
  'csv',
  'json',
  'xlsx',
  'pdf',
  'tcgplayer',
  'cardmarket',
  'deckbox'
] as const

export const EXPORT_SCOPES = [
  'all',
  'inventory',
  'collection',
  'album',
  'wishlist'
] as const

export const EXPORT_STATUSES = [
  'pending',
  'processing',
  'completed',
  'failed'
] as const

export const IMPORT_FORMATS = [
  'csv',
  'json',
  'xlsx',
  'tcgplayer',
  'cardmarket',
  'deckbox'
] as const

export const CONFLICT_RESOLUTIONS = [
  'skip',
  'update',
  'create_new'
] as const

export const IMPORT_STATUSES = [
  'pending',
  'processing',
  'completed',
  'failed'
] as const

export const BACKUP_STATUSES = [
  'pending',
  'processing',
  'completed',
  'failed'
] as const

export const SYNC_STATUSES = [
  'pending',
  'synced',
  'conflict',
  'error'
] as const

export const USER_ROLES = [
  'admin',
  'manager',
  'viewer',
  'guest'
] as const

export const CARD_CONDITIONS_LIST = [
  'Mint',
  'Near Mint',
  'Excellent',
  'Good',
  'Light Played',
  'Played',
  'Poor'
] as const

export const LOCATION_TYPES = [
  'binder',
  'box',
  'sleeve',
  'toploader',
  'display',
  'safe',
  'other'
] as const

export const MOVEMENT_REASONS = [
  'organize',
  'trade',
  'sale',
  'loan',
  'audit',
  'other'
] as const

export const CARD_TYPES = [
  'Normal',
  'Fire',
  'Water',
  'Grass',
  'Electric',
  'Psychic',
  'Ice',
  'Fighting',
  'Poison',
  'Ground',
  'Flying',
  'Bug',
  'Rock',
  'Ghost',
  'Dragon',
  'Dark',
  'Steel',
  'Fairy'
] as const

export const CARD_RARITIES = [
  'Common',
  'Uncommon',
  'Rare',
  'Rare Holo',
  'Rare Ultra',
  'Rare Secret',
  'Rare Rainbow',
  'Rare Shiny',
  'Rare Shiny GX',
  'Rare V',
  'Rare VMAX',
  'Rare VSTAR',
  'Promo',
  'Special'
] as const

export const POKEMON_TYPES = [
  'Normal',
  'Fire',
  'Water',
  'Grass',
  'Electric',
  'Psychic',
  'Ice',
  'Fighting',
  'Poison',
  'Ground',
  'Flying',
  'Bug',
  'Rock',
  'Ghost',
  'Dragon',
  'Dark',
  'Steel',
  'Fairy'
] as const

export const CURRENCIES = [
  { code: 'EUR', symbol: '€', name: 'Euro' },
  { code: 'USD', symbol: '$', name: 'US Dollar' },
  { code: 'GBP', symbol: '£', name: 'British Pound' },
  { code: 'JPY', symbol: '¥', name: 'Japanese Yen' },
  { code: 'AUD', symbol: 'A$', name: 'Australian Dollar' },
  { code: 'CAD', symbol: 'C$', name: 'Canadian Dollar' },
  { code: 'CHF', symbol: 'CHF', name: 'Swiss Franc' }
] as const

export const LANGUAGES = [
  { code: 'en', name: 'English' },
  { code: 'es', name: 'Español' },
  { code: 'fr', name: 'Français' },
  { code: 'de', name: 'Deutsch' },
  { code: 'it', name: 'Italiano' },
  { code: 'ja', name: '日本語' },
  { code: 'ko', name: '한국어' },
  { code: 'zh', name: '中文' },
  { code: 'pt', name: 'Português' }
] as const

export const CARD_RARITY_COLORS: Record<string, string> = {
  'Common': '#a8a878',
  'Uncommon': '#6890f0',
  'Rare': '#f08030',
  'Rare Holo': '#f8d030',
  'Rare Ultra': '#7038f8',
  'Rare Secret': '#f85888',
  'Rare Rainbow': '#ee99ac',
  'Rare Shiny': '#f8d030',
  'Rare Shiny GX': '#f8d030',
  'Rare V': '#f08030',
  'Rare VMAX': '#f08030',
  'Rare VSTAR': '#f85888',
  'Promo': '#ee99ac',
  'Special': '#7038f8'
} as const

export const POKEMON_TYPE_COLORS: Record<string, string> = {
  Normal: '#a8a878',
  Fire: '#f08030',
  Water: '#6890f0',
  Electric: '#f8d030',
  Grass: '#78c850',
  Ice: '#98d8d8',
  Fighting: '#c03028',
  Poison: '#a040a0',
  Ground: '#e0c068',
  Flying: '#a890f0',
  Psychic: '#f85888',
  Bug: '#a8b820',
  Rock: '#b8a038',
  Ghost: '#705898',
  Dragon: '#7038f8',
  Dark: '#705848',
  Steel: '#b8b8d0',
  Fairy: '#ee99ac'
} as const

export const RARITY_ORDER = [
  'Common',
  'Uncommon',
  'Rare',
  'Rare Holo',
  'Rare Ultra',
  'Rare Secret',
  'Rare Rainbow',
  'Rare Shiny',
  'Rare Shiny GX',
  'Rare V',
  'Rare VMAX',
  'Rare VSTAR',
  'Promo',
  'Special'
] as const

export const CONDITION_ORDER = [
  'Mint',
  'Near Mint',
  'Excellent',
  'Good',
  'Light Played',
  'Played',
  'Poor'
] as const

export const LOCATION_TYPE_LABELS: Record<string, string> = {
  binder: 'Binder',
  box: 'Box',
  sleeve: 'Sleeve',
  toploader: 'Toploader',
  display: 'Display',
  safe: 'Safe',
  other: 'Other'
} as const

export const MOVEMENT_REASON_LABELS: Record<string, string> = {
  organize: 'Organitzar',
  trade: 'Intercanvi',
  sale: 'Venda',
  loan: 'Préstec',
  audit: 'Auditoria',
  other: 'Altres'
} as const

export const DUPLICATE_POLICY_LABELS: Record<string, string> = {
  keep_best_condition: 'Mantenir la millor condició',
  keep_first: 'Mantenir el primer',
  keep_all: 'Mantenir tots',
  manual: 'Manual'
} as const

export const DUPLICATE_STATUS_LABELS: Record<string, string> = {
  pending: 'Pendent',
  resolved: 'Resolt',
  ignored: 'Ignorat'
} as const

export const RESOLUTION_ACTION_LABELS: Record<string, string> = {
  merge: 'Fusionar',
  keep_separate: 'Mantenir separats',
  move_to_album: 'Moure a àlbum',
  trade: 'Intercanviar',
  sell: 'Vendre'
} as const

export const EXPORT_FORMAT_LABELS: Record<string, string> = {
  csv: 'CSV',
  json: 'JSON',
  xlsx: 'Excel (XLSX)',
  pdf: 'PDF',
  tcgplayer: 'TCGPlayer',
  cardmarket: 'Cardmarket',
  deckbox: 'Deckbox'
} as const

export const EXPORT_SCOPE_LABELS: Record<string, string> = {
  all: 'Tot',
  inventory: 'Inventari',
  collection: 'Col·lecció',
  album: 'Àlbum',
  wishlist: 'Llista de desitjos'
} as const

export const EXPORT_STATUS_LABELS: Record<string, string> = {
  pending: 'Pendent',
  processing: 'Processant',
  completed: 'Completat',
  failed: 'Fallat'
} as const

export const IMPORT_STATUS_LABELS: Record<string, string> = {
  pending: 'Pendent',
  processing: 'Processant',
  completed: 'Completat',
  failed: 'Fallat'
} as const

export const BACKUP_STATUS_LABELS: Record<string, string> = {
  pending: 'Pendent',
  processing: 'Processant',
  completed: 'Completat',
  failed: 'Fallat'
} as const

export const USER_ROLE_LABELS: Record<string, string> = {
  admin: 'Administrador',
  manager: 'Gestor',
  viewer: 'Visualitzador',
  guest: 'Convidat'
} as const