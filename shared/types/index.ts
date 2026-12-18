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
  description: string | null
  total_cards: number
  total_value: number
  currency: string
  is_public: boolean
  tags: string[]
  owner_id: string
  created_at: string
  updated_at: string
}

export interface Album {
  id: string
  name: string
  description: string | null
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
  created_at: string
}

export interface Location {
  id: string
  name: string
  type: 'binder' | 'box' | 'sleeve' | 'toploader' | 'display' | 'safe' | 'other'
  parent_id: string | null
  capacity: number | null
  description: string | null
  owner_id: string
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
  updated_at: string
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
  updated_at: string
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
  created_at: string
  updated_at: string
}

export interface DuplicateInstance {
  id: string
  group_id: string
  item_id: string
  is_primary: boolean
  condition_score: number
}

export interface DuplicateResolution {
  id: string
  group_id: string
  action: 'merge' | 'keep_separate' | 'move_to_album' | 'trade' | 'sell'
  kept_item_ids: string[]
  moved_to_album_id: string | null
  trade_id: string | null
  sale_price: number | null
  resolved_by: string
  notes: string | null
  created_at: string
  updated_at: string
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

export interface Collection {
  id: string
  name: string
  description: string | null
  total_cards: number
  total_value: number
  currency: string
  owner_id: string
  is_public: boolean
  tags: string[]
  created_at: string
  updated_at: string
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

export interface Album {
  id: string
  name: string
  description: string | null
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
  created_at: string
}

export interface Location {
  id: string
  name: string
  type: string
  parent_id: string | null
  capacity: number | null
  description: string | null
  owner_id: string
  created_at: string
  updated_at: string
}

export interface MovementRecord {
  id: string
  item_id: string
  from_location_id: string | null
  to_location_id: string | null
  reason: string
  quantity: number
  performed_by: string
  notes: string | null
  created_at: string
  updated_at: string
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
  updated_at: string
}

export interface DuplicateGroup {
  id: string
  card_id: string
  card_name: string
  card_set_id: string
  policy: string
  status: string
  owner_id: string
  resolved_at: string | null
  resolved_by: string | null
  resolution_action: string | null
  notes: string | null
  created_at: string
  updated_at: string
}

export interface DuplicateInstance {
  id: string
  group_id: string
  item_id: string
  is_primary: boolean
  condition_score: number
  created_at: string
  updated_at: string
}

export interface DuplicateResolution {
  id: string
  group_id: string
  action: string
  kept_item_ids: string[]
  moved_to_album_id: string | null
  trade_id: string | null
  sale_price: number | null
  resolved_by: string
  notes: string | null
  created_at: string
  updated_at: string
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

export interface Album {
  id: string
  name: string
  description: string | null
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
  created_at: string
  updated_at: string
}

export interface Location {
  id: string
  name: string
  type: string
  parent_id: string | null
  capacity: number | null
  description: string | null
  owner_id: string
  created_at: string
  updated_at: string
}

export interface MovementRecord {
  id: string
  item_id: string
  from_location_id: string | null
  to_location_id: string | null
  reason: string
  quantity: number
  performed_by: string
  notes: string | null
  created_at: string
  updated_at: string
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
  updated_at: string
}

export interface DuplicateGroup {
  id: string
  card_id: string
  card_name: string
  card_set_id: string
  policy: string
  status: string
  owner_id: string
  resolved_at: string | null
  resolved_by: string | null
  resolution_action: string | null
  notes: string | null
  created_at: string
  updated_at: string
}

export interface DuplicateInstance {
  id: string
  group_id: string
  item_id: string
  is_primary: boolean
  condition_score: number
  created_at: string
  updated_at: string
}

export interface DuplicateResolution {
  id: string
  group_id: string
  action: string
  kept_item_ids: string[]
  moved_to_album_id: string | null
  trade_id: string | null
  sale_price: number | null
  resolved_by: string
  notes: string | null
  created_at: string
  updated_at: string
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

export interface Album {
  id: string
  name: string
  description: string | null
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
  created_at: string
  updated_at: string
}

export interface Location {
  id: string
  name: string
  type: string
  parent_id: string | null
  capacity: number | null
  description: string | null
  owner_id: string
  created_at: string
  updated_at: string
}

export interface MovementRecord {
  id: string
  item_id: string
  from_location_id: string | null
  to_location_id: string | null
  reason: string
  quantity: number
  performed_by: string
  notes: string | null
  created_at: string
  updated_at: string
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
  updated_at: string
}

export interface DuplicateGroup {
  id: string
  card_id: string
  card_name: string
  card_set_id: string
  policy: string
  status: string
  owner_id: string
  resolved_at: string | null
  resolved_by: string | null
  resolution_action: string | null
  notes: string | null
  created_at: string
  updated_at: string
}

export interface DuplicateInstance {
  id: string
  group_id: string
  item_id: string
  is_primary: boolean
  condition_score: number
  created_at: string
  updated_at: string
}

export interface DuplicateResolution {
  id: string
  group_id: string
  action: string
  kept_item_ids: string[]
  moved_to_album_id: string | null
  trade_id: string | null
  sale_price: number | null
  resolved_by: string
  notes: string | null
  created_at: string
  updated_at: string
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