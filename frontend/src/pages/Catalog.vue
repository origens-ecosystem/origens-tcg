<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { apiFetch, pokeumFetch } from '@/services/api'
import type { SetSummary, CardSummary } from '@/types/api'

const sets = ref<SetSummary[]>([])
const cards = ref<CardSummary[]>([])
const searchQuery = ref('')
const selectedSet = ref<string | null>(null)
const loading = ref(false)
const viewMode = ref<'sets' | 'cards'>('sets')

async function loadSets() {
  loading.value = true
  try {
    const data = await pokeumFetch<any>('/sets?limit=100')
    if (data?.sets) {
      sets.value = data.sets
    } else if (Array.isArray(data)) {
      sets.value = data
    }
  } catch (e) {
    console.warn('Catalog load failed:', e)
  } finally {
    loading.value = false
  }
}

async function loadCards(setId?: string) {
  loading.value = true
  try {
    const url = setId ? `/cards?set=${setId}&limit=50` : '/cards?limit=50'
    const data = await pokeumFetch<any>(`/cards?${setId ? `set=${setId}&` : ''}limit=50`)
    if (data?.cards) {
      cards.value = data.cards
    } else if (Array.isArray(data)) {
      cards.value = data
    }
    viewMode.value = 'cards'
  } catch (e) {
    console.warn('Cards load failed:', e)
  } finally {
    loading.value = false
  }
}

async function searchCards() {
  if (!searchQuery.value.trim()) return
  loading.value = true
  try {
    const data = await pokeumFetch<any>(`/cards/search?q=${encodeURIComponent(searchQuery.value)}&limit=50`)
    if (data?.cards) {
      cards.value = data.cards
      viewMode.value = 'cards'
    } else if (Array.isArray(data)) {
      cards.value = data
      viewMode.value = 'cards'
    }
  } catch (e) {
    console.warn('Search failed:', e)
  } finally {
    loading.value = false
  }
}

function selectSet(set: any) {
  selectedSet.value = set.id
  loadCards(set.id)
}

function goBackToSets() {
  viewMode.value = 'sets'
  selectedSet.value = null
  cards.value = []
}
</script>

<template>
  <div class="module" data-module="catalog">
    <div class="section-header">
      <h2 class="section-title">M01 Catàleg Pokémon</h2>
      <div class="section-actions">
        <div class="search-box" style="width:280px;">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" v-model="searchQuery" @keyup.enter="searchCards" placeholder="Cercar targeta, set, número..." id="catalogSearch">
        </div>
        <button class="btn btn-secondary" @click="loadSets"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg> Filtres</button>
      </div>
    </div>

    <div v-if="viewMode === 'sets'">
      <div class="section-header">
        <h2 class="section-title">Col·leccions (Sets)</h2>
        <span v-if="loading" class="status-value">Carregant...</span>
      </div>
      <div class="cards-grid" v-if="!loading && sets.length > 0">
        <article class="card-tile" v-for="set in sets" :key="set.id" @click="selectSet(set)">
          <div class="card-image">
            <img v-if="set.logo" :src="set.logo" :alt="set.name" loading="lazy">
            <template v-else>
              <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <rect x="2" y="4" width="20" height="16" rx="2"/>
              </svg>
            </template>
            <span class="card-rarity">{{ set.cardCount?.total || 0 }} cartes</span>
          </div>
          <div class="card-info">
            <h3 class="card-name">{{ set.name }}</h3>
            <div class="card-set"><span></span>{{ set.id.toUpperCase() }}</div>
          </div>
          <div class="card-footer">
            <span class="card-price">{{ set.cardCount?.total || 0 }} cartes</span>
            <span class="card-condition">{{ set.series || 'Base' }}</span>
          </div>
        </article>
      </div>
      <div v-if="!loading && sets.length === 0" class="empty-state" style="grid-column:1/-1">
        <h3>Cap set trobat</h3>
        <p>Connecta pokeum al port 8000</p>
      </div>
    </div>

    <div v-if="viewMode === 'cards'">
      <div class="section-header">
        <h2 class="section-title">{{ selectedSet ? 'Targetes del set' : 'Resultats de la cerca' }}</h2>
        <div class="section-actions">
          <button v-if="selectedSet" class="btn btn-secondary" @click="goBackToSets">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 12 12 5 5"/></svg>
            Tornar als sets
          </button>
        </div>
      </div>
      <div class="cards-grid" v-if="!loading && cards.length > 0">
        <article class="card-tile" v-for="card in cards" :key="card.card_id || card.id">
          <div class="card-image">
            <img v-if="card.image_url" :src="card.image_url" :alt="card.name" loading="lazy">
            <template v-else>
              <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <rect x="2" y="4" width="20" height="16" rx="2"/>
              </svg>
            </template>
            <span class="card-type-badge" :style="{background: getTypeColor(card.type || 'Normal')}">{{ card.type || 'Normal' }}</span>
            <span class="card-rarity">{{ card.rarity || 'Common' }}</span>
          </div>
          <div class="card-info">
            <h3 class="card-name">{{ card.name }}</h3>
            <div class="card-set"><span></span>{{ card.set_name || card.set?.name || '' }} #{{ card.number || card.collector_number }}</div>
          </div>
          <div class="card-footer">
            <span class="card-price">{{ card.price ? '€' + Number(card.price).toFixed(2) : '—' }}</span>
            <span class="card-condition">{{ card.rarity || 'Common' }}</span>
          </div>
        </article>
      </div>
      <div v-if="loading" class="empty-state" style="grid-column:1/-1">
        <div class="spinner"></div>
        <p>Carregant targetes...</p>
      </div>
      <div v-if="!loading && cards.length === 0" class="empty-state" style="grid-column:1/-1">
        <h3>Cap targeta trobada</h3>
        <p>Prova amb una altra cerca o selecciona un set</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { pokeumFetch } from '@/services/api'
import type { SetSummary, CardSummary } from '@/types/api'

const sets = ref<any[]>([])
const cards = ref<any[]>([])
const searchQuery = ref('')
const selectedSet = ref<string | null>(null)
const loading = ref(false)
const viewMode = ref<'sets' | 'cards'>('sets')

const getTypeColor = (type: string) => {
  const colors: Record<string, string> = {
    Fire: '#f08030', Water: '#6890f0', Grass: '#78c850', Electric: '#f8d030',
    Psychic: '#f85888', Ice: '#98d8d8', Dragon: '#7038f8', Dark: '#705848',
    Fairy: '#ee99ac', Normal: '#a8a878', Fighting: '#c03028', Poison: '#a040a0',
    Ground: '#e0c068', Flying: '#a890f0', Bug: '#a8b820', Rock: '#b8a038',
    Ghost: '#705898', Steel: '#b8b8d0', Fairy: '#ee99ac'
  }
  return colors[type] || '#a8a878'
}

async function loadSets() {
  loading.value = true
  try {
    const data = await pokeumFetch<any>('/sets?limit=100')
    if (data?.sets) {
      sets.value = data.sets
    } else if (Array.isArray(data)) {
      sets.value = data
    }
  } catch (e) {
    console.warn('Catalog load failed:', e)
  } finally {
    loading.value = false
  }
}

async function loadCards(setId?: string) {
  loading.value = true
  try {
    const url = setId ? `/cards?set=${setId}&limit=50` : '/cards?limit=50'
    const data = await pokeumFetch<any>(`/cards?${setId ? `set=${setId}&` : ''}limit=50`)
    if (data?.cards) {
      cards.value = data.cards
    } else if (Array.isArray(data)) {
      cards.value = data
    }
    viewMode.value = 'cards'
  } catch (e) {
    console.warn('Cards load failed:', e)
  } finally {
    loading.value = false
  }
}

async function searchCards() {
  if (!searchQuery.value.trim()) return
  loading.value = true
  try {
    const data = await pokeumFetch<any>(`/cards/search?q=${encodeURIComponent(searchQuery.value)}&limit=50`)
    if (data?.cards) {
      cards.value = data.cards
      viewMode.value = 'cards'
    } else if (Array.isArray(data)) {
      cards.value = data
      viewMode.value = 'cards'
    }
  } catch (e) {
    console.warn('Search failed:', e)
  } finally {
    loading.value = false
  }
}

function selectSet(set: any) {
  selectedSet.value = set.id
  loadCards(set.id)
}

function goBackToSets() {
  viewMode.value = 'sets'
  selectedSet.value = null
  cards.value = []
}

onMounted(() => {
  loadSets()
})
</script>

<template>
  <div class="module" data-module="catalog">
    <div class="section-header">
      <h2 class="section-title">M01 Catàleg Pokémon</h2>
      <div class="section-actions">
        <div class="search-box" style="width:280px;">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" v-model="searchQuery" @keyup.enter="searchCards" placeholder="Cercar targeta, set, número..." id="catalogSearch">
        </div>
        <button class="btn btn-secondary"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg> Filtres</button>
      </div>
    </div>

    <div v-if="viewMode === 'sets'">
      <div class="section-header">
        <h2 class="section-title">Col·leccions (Sets)</h2>
        <span v-if="loading" class="status-value">Carregant...</span>
      </div>
      <div class="cards-grid" v-if="!loading && sets.length > 0">
        <article class="card-tile" v-for="set in sets" :key="set.id" @click="selectSet(set)">
          <div class="card-image">
            <img v-if="set.logo" :src="set.logo" :alt="set.name" loading="lazy">
            <template v-else>
              <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="4" width="20" height="16" rx="2"/></svg>
            </template>
            <span class="card-rarity">{{ set.cardCount?.total || 0 }} cartes</span>
          </div>
          <div class="card-info">
            <h3 class="card-name">{{ set.name }}</h3>
            <div class="card-set"><span></span>{{ set.id.toUpperCase() }}</div>
          </div>
          <div class="card-footer">
            <span class="card-price">{{ set.cardCount?.total || 0 }} cartes</span>
            <span class="card-condition">{{ set.series || 'Base' }}</span>
          </div>
        </article>
      </div>
      <div v-if="!loading && sets.length === 0" class="empty-state" style="grid-column:1/-1">
        <h3>Catàleg no disponible</h3>
        <p>Connecta pokeum al port 8000</p>
      </div>
    </div>

    <div v-if="viewMode === 'cards'">
      <div class="section-header">
        <h2 class="section-title">{{ selectedSet ? 'Targetes del set' : 'Resultats de la cerca' }}</h2>
        <div class="section-actions">
          <button v-if="selectedSet" class="btn btn-secondary" @click="goBackToSets">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 12 12 5 5"/></svg>
            Tornar als sets
          </button>
        </div>
      </div>
      <div class="cards-grid" v-if="!loading && cards.length > 0">
        <article class="card-tile" v-for="card in cards" :key="card.card_id || card.id">
          <div class="card-image">
            <img v-if="card.image_url" :src="card.image_url" :alt="card.name" loading="lazy">
            <template v-else>
              <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="4" width="20" height="16" rx="2"/></svg>
            </template>
            <span class="card-type-badge" :style="{background: getTypeColor(card.type || 'Normal')}">{{ card.type || 'Normal' }}</span>
            <span class="card-rarity">{{ card.rarity || 'Common' }}</span>
          </div>
          <div class="card-info">
            <h3 class="card-name">{{ card.name }}</h3>
            <div class="card-set"><span></span>{{ card.set_name || card.set?.name || '' }} #{{ card.number || card.collector_number }}</div>
          </div>
          <div class="card-footer">
            <span class="card-price">{{ card.price ? '€' + Number(card.price).toFixed(2) : '—' }}</span>
            <span class="card-condition">{{ card.rarity || 'Common' }}</span>
          </div>
        </article>
      </div>
      <div v-if="loading" class="empty-state" style="grid-column:1/-1">
        <div class="spinner"></div>
        <p>Carregant targetes...</p>
      </div>
      <div v-if="!loading && cards.length === 0" class="empty-state" style="grid-column:1/-1">
        <h3>Cap targeta trobada</h3>
        <p>Prova amb una altra cerca o selecciona un set</p>
      </div>
    </div>
  </div>
</template>