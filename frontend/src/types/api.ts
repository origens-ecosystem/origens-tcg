export interface HealthResponse {
  status: 'ok' | 'degraded' | 'down'
  cards_indexed: number
  embedder_loaded: boolean
  embedder_id: string
  database_connected: boolean
  storage_available: boolean
  version: string
  uptime_seconds: number
}

export interface CardSummary {
  card_id: string
  name: string
  set: { id: string; name: string; code: string }
  number: string
  rarity: string
  image_url: string
  variants: Array<{ kind: string; present: boolean; confidence: number }>
}

export interface CardDetail extends CardSummary {
  type_line: string
  text: string
  mana_cost: string
  hp: string
  artist: string
  flavor_text: string
  regulation_mark: string
  legalities: Record<string, string>
  prices: {
    normal: number | null
    foil: number | null
    holofoil: number | null
    reverse_holofoil: number | null
  }
  images: { small: string; large: string }
  variants: Array<{ kind: string; present: boolean; confidence: number }>
}

export interface SetSummary {
  id: string
  name: string
  code: string
  logo_url: string
  symbol_url: string
  card_count: { total: number; official: number }
  release_date: string
  series: string
}

export interface CardSearchResponse {
  data: CardSummary[]
  pagination: { page: number; per_page: number; total: number; total_pages: number }
}

export interface InventoryItem {
  id: string
  card_id: string
  card_name: string
  card_set_id: string
  card_set_name: string
  card_number: string
  card_rarity: string
  quantity: number
  condition: string
  language: string
  foil: boolean
  signed: boolean
  graded: boolean
  grade_company: string | null
  grade_value: string | null
  purchase_price: number | null
  purchase_date: string | null
  current_market_price: number | null
  location_id: string | null
  collection_id: string | null
  album_id: string | null
  notes: string | null
  created_at: string
  updated_at: string
}

export interface Collection {
  id: string
  name: string
  description: string
  total_cards: number
  total_value: number
  currency: string
  is_public: boolean
  tags: string[]
  created_at: string
  updated_at: string
}

export interface Location {
  id: string
  name: string
  type: 'binder' | 'box' | 'sleeve' | 'toploader' | 'display' | 'safe' | 'other'
  parent_id: string | null
  capacity: number | null
  description: string | null
  created_at: string
  updated_at: string
}

export interface MovementRecord {
  id: string
  item_id: string
  from_location_id: string | null
  to_location_id: string | null
  reason: 'organize' | 'trade' | 'sale' | 'loan' | 'audit' | 'other'
  quantity: number
  performed_by: string
  notes: string | null
  created_at: string
}

export interface ConditionAssessment {
  id: string
  item_id: string
  assessed_by: string
  overall_condition: string
  centering: number
  corners: number
  edges: number
  surface: number
  notes: string | null
  images: string[]
  created_at: string
}

export interface DuplicateGroup {
  id: string
  card_id: string
  card_name: string
  card_set_id: string
  policy: 'keep_best_condition' | 'keep_first' | 'keep_all' | 'manual'
  status: 'pending' | 'resolved' | 'ignored'
  owner_id: string
  resolved_at: string | null
  resolved_by: string | null
  resolution_action: 'merge' | 'keep_separate' | 'move_to_album' | 'trade' | 'sell' | null
  notes: string | null
  instances: Array<{
    id: string
    item_id: string
    is_primary: boolean
    condition_score: number
    item: InventoryItem
  }>
}

export interface DuplicateResolutionRequest {
  action: 'merge' | 'keep_separate' | 'move_to_album' | 'trade' | 'sell'
  keep_item_ids: string[]
  target_album_id: string | null
  trade_id: string | null
  sale_price: number | null
  notes: string | null
}

export interface DuplicateStats {
  total_groups: number
  pending_groups: number
  total_duplicate_cards: number
  potential_value_recovery: number
}

export interface Album {
  id: string
  name: string
  description: string
  cover_image_url: string | null
  is_public: boolean
  tags: string[]
  total_cards: number
  total_value: number
  owner_id: string
  created_at: string
  updated_at: string
}

export interface AlbumCard {
  id: string
  album_id: string
  item_id: string
  position: number
  page: number
  slot: number
}

export interface CollectionValueHistory {
  id: string
  collection_id: string
  day: string
  total_value: number
  card_count: number
  currency: string
}

export interface PriceTrend {
  id: string
  card_id: string
  card_name: string
  card_set_id: string
  day: string
  price_normal: number | null
  price_foil: number | null
  price_holofoil: number | null
  currency: string
  source: string
}

export interface SetCompletionStats {
  id: string
  collection_id: string
  set_id: string
  set_name: string
  set_code: string
  owned_count: number
  total_count: number
  completion_percentage: number
  missing_cards: string[]
  last_updated: string
}

export interface AnalyticsSummary {
  total_value: number
  value_change_30d: number
  value_change_90d: number
  top_gainers: Array<{ card_id: string; name: string; change_percent: number }>
  top_losers: Array<{ card_id: string; name: string; change_percent: number }>
  set_completion: SetCompletionStats[]
  condition_distribution: Record<string, number>
  rarity_distribution: Record<string, number>
  total_cards_catalog: number
  total_inventory_items: number
  total_collection_value: number
  duplicate_groups: number
}

export interface ExportRequest {
  format: 'csv' | 'json' | 'xlsx' | 'pdf' | 'tcgplayer' | 'cardmarket' | 'deckbox'
  scope: 'all' | 'inventory' | 'collection' | 'album' | 'wishlist'
  collection_id: string | null
  album_id: string | null
  filters: Record<string, any>
}

export interface ExportJob {
  id: string
  owner_id: string
  format: string
  scope: string
  collection_id: string | null
  album_id: string | null
  filters: Record<string, any>
  status: 'pending' | 'processing' | 'completed' | 'failed'
  download_url: string | null
  file_size: number | null
  record_count: number | null
  error_message: string | null
  expires_at: string | null
  completed_at: string | null
  created_at: string
}

export interface ImportRequest {
  format: 'csv' | 'json' | 'xlsx' | 'tcgplayer' | 'cardmarket' | 'deckbox'
  target_collection_id: string | null
  conflict_resolution: 'skip' | 'update' | 'create_new'
  dry_run: boolean
}

export interface ImportError {
  row: number
  field: string
  message: string
}

export interface ImportResult {
  imported: number
  updated: number
  skipped: number
  errors: Array<{ row: number; field: string; message: string }>
}

export interface BackupRequest {
  include_images: boolean
  encryption_password: string | null
}

export interface BackupJob {
  id: string
  owner_id: string
  include_images: boolean
  status: 'pending' | 'processing' | 'completed' | 'failed'
  download_url: string | null
  file_size: number | null
  tables_included: string[]
  record_counts: Record<string, number>
  error_message: string | null
  expires_at: string | null
  completed_at: string | null
  created_at: string
}

export interface SyncStatus {
  id: string
  user_id: string
  device_id: string
  device_name: string | null
  device_type: string | null
  last_sync_at: string | null
  pending_changes: number
  conflicts_count: number
  last_error: string | null
  app_version: string | null
}

export interface PushSubscription {
  id: string
  user_id: string
  endpoint: string
  p256dh: string
  auth: string
  user_agent: string | null
  topics: string[]
  is_active: boolean
  created_at: string
}

export interface OfflineQueueItem {
  id: string
  user_id: string
  device_id: string
  action: string
  resource_type: string
  resource_id: string | null
  payload: Record<string, any>
  retries: number
  max_retries: number
  last_error: string | null
  processed_at: string | null
  created_at: string
}

export interface AuditLog {
  id: string
  user_id: string | null
  action: string
  resource_type: string
  resource_id: string | null
  details: Record<string, any>
  ip_address: string | null
  user_agent: string | null
  created_at: string
}

export interface User {
  id: string
  email: string
  username: string
  display_name: string
  role: 'admin' | 'manager' | 'viewer' | 'guest'
  permissions: string[]
  avatar_url: string | null
  is_active: boolean
  is_verified: boolean
  last_login_at: string | null
  created_at: string
  updated_at: string
}

export interface LoginRequest {
  email: string
  password: string
  remember_me: boolean
}

export interface LoginResponse {
  access_token: string
  refresh_token: string
  token_type: 'Bearer'
  expires_in: number
  user: User
}

export interface TokenPayload {
  sub: string
  email: string
  role: string
  permissions: string[]
  exp: number
  iat: number
  type: 'access' | 'refresh'
}

export interface PaginatedResponse<T> {
  data: T[]
  pagination: {
    page: number
    per_page: number
    total: number
    total_pages: number
  }
}