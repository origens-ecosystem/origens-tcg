import type { AnalyticsSummary, HealthResponse, InventoryItem, Collection, CardDetail } from '@/types/api'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8001/api'
const POKEUM_BASE = import.meta.env.VITE_POKEUM_URL || 'http://localhost:8000/api'

async function request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const url = endpoint.startsWith('http') ? endpoint : `${API_BASE}${endpoint}`
  const res = await fetch(url, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ message: 'Error desconegut' }))
    throw new Error(err.message || `HTTP ${res.status}`)
  }
  return res.json()
}

async function pokeumRequest<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const url = endpoint.startsWith('http') ? endpoint : `${POKEUM_BASE}${endpoint}`
  const res = await fetch(url, { ...options })
  if (!res.ok) throw new Error(`Pokeum error: ${res.status}`)
  return res.json()
}

export async function apiFetch<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  return request<T>(endpoint, options)
}

export async function pokeumFetch<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  return pokeumRequest<T>(endpoint, options)
}

export async function checkBackendHealth() {
  try {
    const [backend, pokeum] = await Promise.allSettled([
      fetch(`${API_BASE}/health`).then(r => r.ok),
      fetch(`${import.meta.env.VITE_POKEUM_URL || 'http://127.0.0.1:8000'}/api/health`).then(r => r.ok)
    ])
    return { backend: backend.status === 'fulfilled' && backend.value, pokeum: pokeum.status === 'fulfilled' && pokeum.value }
  } catch (e) { return { backend: false, pokeum: false } }
}

export async function loadDashboard() {
  try {
    const analytics = await fetch(`${API_BASE}/analytics/summary`).then(r => r.ok ? r.json() : null).catch(() => null)
    if (analytics) {
      const data = analytics as any
      return {
        cards: data.total_cards_catalog ?? data.total_cards ?? 0,
        items: data.total_inventory_items ?? data.total_items ?? 0,
        value: data.total_collection_value ?? data.total_value ?? 0,
        duplicates: data.duplicate_groups ?? data.duplicates ?? 0,
      }
    }
  } catch (e) { console.warn('Dashboard load failed:', e) }
  return { cards: 0, items: 0, value: 0, duplicates: 0 }
}

export async function loadCatalog() {
  try {
    const sets = await fetch(`${import.meta.env.VITE_POKEUM_URL || 'http://127.0.0.1:8000'}/api/sets?limit=12`).then(r => r.ok ? r.json() : null)
    return sets?.sets || sets || []
  } catch (e) { console.warn('Catalog load failed:', e); return [] }
}

export async function loadInventory() {
  try {
    const [items, collections] = await Promise.allSettled([
      fetch(`${API_BASE}/inventory?limit=24`).then(r => r.ok ? r.json() : null),
      fetch(`${API_BASE}/collections`).then(r => r.ok ? r.json() : null)
    ])
    return { items: items.status === 'fulfilled' ? (items.value.data || items.value) : [], collections: collections.status === 'fulfilled' ? (collections.value.data || collections.value) : [] }
  } catch (e) { console.warn('Inventory load failed:', e); return { items: [], collections: [] } }
}

export async function loadAlbums() {
  try {
    const res = await fetch(`${API_BASE}/albums`).then(r => r.ok ? r.json() : null)
    return res?.data || res || []
  } catch (e) { console.warn('Albums load failed:', e); return [] }
}