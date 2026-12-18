<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { apiFetch } from '@/services/api'
import type { InventoryItemResponse, CollectionResponse } from '@/types/api'

const items = ref<InventoryItemResponse[]>([])
const collections = ref<CollectionResponse[]>([])
const loading = ref(false)
const showAddModal = ref(false)
const showCollectionModal = ref(false)

const newItem = ref({
  card_id: '',
  quantity: 1,
  condition: 'Near Mint',
  language: 'en',
  foil: false,
  signed: false,
  graded: false,
  grade_company: '',
  grade_value: '',
  collection_id: '',
  location_id: '',
  notes: ''
})

const newCollection = ref({
  name: '',
  description: '',
  currency: 'EUR',
  is_public: false
})

async function loadInventory() {
  loading.value = true
  try {
    const [itemsRes, collectionsRes] = await Promise.allSettled([
      apiFetch<any>('/inventory?limit=24'),
      apiFetch<any>('/collections')
    ])
    if (itemsRes.status === 'fulfilled') {
      items.value = itemsRes.value.data || itemsRes.value
    }
    if (collectionsRes.status === 'fulfilled') {
      collections.value = collectionsRes.value.data || collectionsRes.value
    }
  } catch (e) {
    console.warn('Inventory load failed:', e)
  } finally {
    loading.value = false
  }
}

async function submitAddItem(e: Event) {
  e.preventDefault()
  try {
    const data = { ...newItem.value, quantity: parseInt(newItem.value.quantity) }
    data.foil = newItem.value.foil
    data.signed = newItem.value.signed
    data.collection_id = newItem.value.collection_id || null
    data.location_id = newItem.value.location_id || null
    await apiFetch('/inventory', { method: 'POST', body: JSON.stringify(data) })
    toast('Exemplar afegit correctament', 'success')
    closeModal()
    await loadInventory()
  } catch (err: any) {
    toast(err.message, 'error')
  }
}

async function submitAddCollection(e: Event) {
  e.preventDefault()
  try {
    const data = { ...newCollection.value, is_public: newCollection.value.is_public }
    await apiFetch('/collections', { method: 'POST', body: JSON.stringify(data) })
    toast('Col·lecció creada', 'success')
    closeModal()
    await loadInventory()
  } catch (err: any) {
    toast(err.message, 'error')
  }
}

function openModal(modal: string) {
  if (modal === 'addItemModal') showAddModal.value = true
  if (modal === 'addCollectionModal') showCollectionModal.value = true
}

function closeModal() {
  showAddModal.value = false
  showCollectionModal.value = false
}

const getTypeColor = (type: string) => {
  const colors: Record<string, string> = { Fire:'#f08030', Water:'#6890f0', Grass:'#78c850', Electric:'#f8d030', Psychic:'#f85888', Ice:'#98d8d8', Dragon:'#7038f8', Dark:'#705848', Fairy:'#ee99ac', Normal:'#a8a878', Fighting:'#c03028', Poison:'#a040a0', Ground:'#e0c068', Flying:'#a890f0', Bug:'#a8b820', Rock:'#b8a038', Ghost:'#705898', Steel:'#b8b8d0' }
  return colors[type] || '#a8a878'
}

onMounted(() => {
  loadInventory()
})
</script>

<template>
  <div class="module" data-module="inventory">
    <div class="section-header">
      <h2 class="section-title">M02 Inventari i Col·leccions</h2>
      <div class="section-actions">
        <button class="btn btn-primary" @click="showAddModal = true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg> Afegir Exemplar</button>
        <button class="btn btn-secondary" @click="showCollectionModal = true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="8" y1="12" x2="16" y2="12"/><line x1="12" y1="8" x2="12" y2="16"/></svg> Nova Col·lecció</button>
      </div>
    </div>
    <div class="cards-grid" id="inventoryGrid" v-if="!loading && items.length > 0">
      <article class="card-tile" v-for="item in items" :key="item.id">
        <div class="card-image">
          <img v-if="item.image_url" :src="item.image_url" :alt="item.card_name" loading="lazy">
          <template v-else>
            <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="4" width="20" height="16" rx="2"/></svg>
          </template>
          <span class="card-type-badge" :style="{background: getTypeColor(item.card_type || 'Normal')}">{{ item.card_type || 'Normal' }}</span>
          <span class="card-rarity">{{ item.rarity || 'Common' }}</span>
        </div>
        <div class="card-info">
          <h3 class="card-name">{{ item.card_name || item.name }}</h3>
          <div class="card-set"><span></span>{{ item.card_set_name || item.set_name }} #{{ item.card_number }}</div>
        </div>
        <div class="card-footer">
          <span class="card-price">{{ item.current_market_price ? '€' + Number(item.current_market_price).toFixed(2) : '—' }}</span>
          <span class="card-condition">{{ item.condition || 'Near Mint' }}</span>
        </div>
      </article>
      <article class="card-tile add-card" @click="showAddModal = true" v-else>
        <div class="card-image">
          <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
        </div>
        <div class="card-info">
          <h3 class="card-name">Afegir Exemplar</h3>
        </div>
      </article>
    </div>
    <div v-if="!loading && items.length === 0" class="empty-state" style="grid-column:1/-1">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>
      <h3>Inventari buit</h3>
      <p>Afegeix el teu primer exemplar</p>
      <button class="btn btn-primary" style="margin-top:16px" @click="showAddModal = true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg> Afegir Exemplar</button>
    </div>
  </div>
</template>