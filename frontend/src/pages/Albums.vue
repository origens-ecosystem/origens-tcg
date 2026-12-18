<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { apiFetch } from '@/services/api'
import type { AlbumResponse, AlbumCardResponse } from '@/types/api'

const albums = ref<any[]>([])
const loading = ref(false)
const showAddModal = ref(false)
const selectedAlbum = ref<any | null>(null)

const newAlbum = ref({
  name: '',
  description: '',
  cover_image_url: '',
  is_public: false,
  tags: ''
})

async function loadAlbums() {
  loading.value = true
  try {
    const res = await apiFetch<any>('/albums')
    albums.value = res.data || res
  } catch (e) {
    console.warn('Albums load failed:', e)
  } finally {
    loading.value = false
  }
}

async function submitAddAlbum(e: Event) {
  e.preventDefault()
  try {
    const data = {
      ...newAlbum.value,
      is_public: newAlbum.value.is_public,
      tags: newAlbum.value.tags ? newAlbum.value.tags.split(',').map(t => t.trim()).filter(Boolean) : []
    }
    await apiFetch('/albums', { method: 'POST', body: JSON.stringify(data) })
    toast('Àlbum creat', 'success')
    closeModal()
    await loadAlbums()
  } catch (err: any) {
    toast(err.message, 'error')
  }
}

async function openAlbum(albumId: string) {
  try {
    const res = await apiFetch<any>(`/albums/${albumId}`)
    selectedAlbum.value = res
  } catch (err) {
    toast('Error obrint àlbum', 'error')
  }
}

function closeAlbumDetail() {
  selectedAlbum.value = null
}

function closeModal() {
  showAddModal.value = false
}

async function submitAddAlbum(e: Event) {
  e.preventDefault()
  try {
    const data = {
      ...newAlbum.value,
      is_public: newAlbum.value.is_public,
      tags: newAlbum.value.tags ? newAlbum.value.tags.split(',').map(t => t.trim()).filter(Boolean) : []
    }
    await apiFetch('/albums', { method: 'POST', body: JSON.stringify(data) })
    toast('Àlbum creat', 'success')
    closeModal()
    await loadAlbums()
  } catch (err: any) {
    toast(err.message, 'error')
  }
}

function closeModal() {
  showAddModal.value = false
  newAlbum.value = { name: '', description: '', cover_image_url: '', is_public: false, tags: '' }
}

function openAlbum(albumId: string) {
  toast(`Obrint àlbum ${albumId} - en desenvolupament`, 'info')
}
</script>

<template>
  <div class="module" data-module="albums">
    <div class="section-header">
      <h2 class="section-title">M08 Àlbums Virtuals</h2>
      <div class="section-actions">
        <button class="btn btn-primary" @click="showAddModal = true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="8" y1="12" x2="16" y2="12"/><line x1="12" y1="8" x2="12" y2="16"/></svg> Nou Àlbum</button>
      </div>
    </div>
    <div class="cards-grid" v-if="!loading && albums.length > 0">
      <article class="card-tile" v-for="album in albums" :key="album.id" @click="openAlbum(album.id)">
        <div class="card-image">
          <img v-if="album.cover_image_url" :src="album.cover_image_url" :alt="album.name" loading="lazy">
          <template v-else>
            <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="4" width="20" height="16" rx="2"/></svg>
          </template>
          <span class="card-rarity">{{ album.total_cards || 0 }} cartes</span>
        </div>
        <div class="card-info">
          <h3 class="card-name">{{ album.name }}</h3>
          <div class="card-set"><span></span>{{ album.tags?.join(', ') || 'Sense tags' }}</div>
        </div>
        <div class="card-footer">
          <span class="card-price">{{ album.total_value ? '€' + Number(album.total_value).toFixed(2) : '—' }}</span>
          <span class="card-condition">{{ album.is_public ? 'Públic' : 'Privat' }}</span>
        </div>
      </article>
    </div>
    <div v-if="!loading && albums.length === 0" class="empty-state" style="grid-column:1/-1">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="4" width="20" height="16" rx="2"/></svg>
      <h3>Cap àlbum creat</h3>
      <p>Crea el teu primer àlbum personalitzat</p>
      <button class="btn btn-primary" style="margin-top:16px" @click="showAddModal = true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="8" y1="12" x2="16" y2="12"/><line x1="12" y1="8" x2="12" y2="16"/></svg> Crear Àlbum</button>
    </div>

    <!-- Album Detail Modal -->
    <div class="modal-overlay" v-if="selectedAlbum" @click="closeAlbumDetail">
      <div class="modal" @click.stop>
        <div class="modal-header">
          <h3 class="modal-title font-pixel">{{ selectedAlbum.name }}</h3>
          <button class="modal-close" @click="closeAlbumDetail"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg></button>
        </div>
        <div class="modal-body">
          <div class="album-view">
            <div class="album-sidebar">
              <div class="album-info-card">
                <div class="album-cover">
                  <img v-if="selectedAlbum.cover_image_url" :src="selectedAlbum.cover_image_url" :alt="selectedAlbum.name">
                  <template v-else>
                    <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="4" width="20" height="16" rx="2"/></svg>
                  </template>
                </div>
                <h3 class="album-title">{{ selectedAlbum.name }}</h3>
                <div class="album-meta">
                  <div class="album-stat"><span>{{ selectedAlbum.total_cards || 0 }}</span><span>Cartes</span></div>
                  <div class="album-stat"><span>{{ selectedAlbum.total_value ? '€' + Number(selectedAlbum.total_value).toFixed(2) : '—' }}</span><span>Valor</span></div>
                </div>
                <div class="album-actions">
                  <button class="btn btn-primary" style="flex:1">Editar àlbum</button>
                  <button class="btn btn-secondary" @click="closeAlbumDetail">Tancar</button>
                </div>
              </div>
              <div class="album-cards-list">
                <p>Targetes de l'àlbum - en desenvolupament</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>