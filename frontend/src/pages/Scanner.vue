<script setup lang="ts">
import { ref } from 'vue'
import { pokeumFetch } from '@/services/api'
import type { IdentifyResponse } from '@/types/api'

const dropzone = ref<HTMLElement | null>(null)
const fileInput = ref<HTMLInputElement | null>(null)
const previewGrid = ref<HTMLElement | null>(null)
const resultsContainer = ref<HTMLElement | null>(null)
const loading = ref(false)
const dragActive = ref(false)

function handleFiles(files: FileList) {
  if (!files.length) return
  previewGrid.value!.innerHTML = ''
  previewGrid.value!.style.display = 'grid'
  resultsContainer.value!.innerHTML = ''
  resultsContainer.value!.style.display = 'none'
  Array.from(files).slice(0, 5).forEach((file) => {
    if (!file.type.startsWith('image/')) return
    const url = URL.createObjectURL(file)
    const div = document.createElement('div')
    div.style.position = 'relative'
    div.innerHTML = `<img src="${url}" alt="${file.name}" loading="lazy"><button class="slot-btn" onclick="this.parentElement.remove(); checkPreviewEmpty()" aria-label="Eliminar"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg></button>`
    previewGrid.value!.appendChild(div)
  })
  previewGrid.value!.style.display = 'grid'
}

function checkPreviewEmpty() {
  if (previewGrid.value && previewGrid.value.children.length === 0) {
    previewGrid.value.style.display = 'none'
  }
}

async function identifyImages(files: FileList) {
  const resultsContainer = document.getElementById('resultsContainer')!
  resultsContainer.innerHTML = ''
  resultsContainer.style.display = 'block'
  
  for (const file of Array.from(files).slice(0, 5)) {
    if (!file.type.startsWith('image/')) continue
    const fd = new FormData()
    fd.append('file', file)
    fd.append('top_k', '5')
    const card = document.createElement('div')
    card.className = 'scanner-result-card'
    card.innerHTML = '<div style="padding:20px;text-align:center;color:var(--text-muted)">Identificant...</div>'
    resultsContainer.appendChild(card)
    try {
      const res = await fetch(`http://127.0.0.1:8000/api/identify`, { method: 'POST', body: fd })
      const data = await res.json()
      renderScannerResult(card, data, file)
    } catch (e: any) {
      card.innerHTML = `<div style="padding:20px;color:#c03028">Error: ${e.message}</div>`
    }
  }
}

function renderScannerResult(card: HTMLDivElement, data: any, file: File) {
  const match = data.match
  const url = URL.createObjectURL(file)
  card.innerHTML = `
    <img class="scanner-result-image" src="${url}" alt="Scan">
    <div class="scanner-result-info">
      <div class="scanner-result-name">${match ? match.name : 'No identificada'}</div>
      <div class="scanner-result-meta">
        ${match ? `<span>${match.set?.name} ${match.number}</span>` : ''}
        ${match ? `<span>${match.rarity}</span>` : ''}
        ${data.status ? `<span class="${data.status === 'confident' ? 'stat-trend up' : 'stat-trend down'}">${data.status}</span>` : ''}
      </div>
      <div class="scanner-result-confidence">
        <div class="confidence-bar"><div class="confidence-fill" style="width:${match?.confidence ? match.confidence * 100 : 0}%"></div></div>
        <span class="confidence-value">${match?.confidence ? Math.round(match.confidence * 100) + '%' : '0%'}</span>
      </div>
      <div class="scanner-result-actions">
        <button class="btn btn-primary btn-sm" onclick="addScanToInventory('${data.match?.card_id}')">Afegir a l'inventari</button>
        <button class="btn btn-secondary btn-sm" onclick="this.closest('.scanner-result-card').remove()">Descartar</button>
      </div>
    </div>
  `
}

function addScanToInventory(cardId: string) {
  if (!cardId) return alert('No hi ha card_id')
  alert(`Afegint ${cardId} a l'inventari...`)
}

onMounted(() => {
  const dropzone = document.getElementById('dropzone')
  const fileInput = document.getElementById('fileInput')
  const previewGrid = document.getElementById('previewGrid')
  const resultsContainer = document.getElementById('resultsContainer')

  ;['dragenter','dragover','dragleave','drop'].forEach(evt => dropzone.addEventListener(evt, e => { e.preventDefault(); e.stopPropagation(); }))
  ;['dragenter','dragover'].forEach(evt => dropzone.addEventListener(evt, () => dropzone.classList.add('active')))
  ;['dragleave','drop'].forEach(evt => dropzone.addEventListener(evt, () => dropzone.classList.remove('active')))
  dropzone.addEventListener('drop', e => { e.preventDefault(); e.stopPropagation(); handleFiles(e.dataTransfer.files) })
  document.getElementById('fileInput')!.addEventListener('change', e => identifyImages(e.target.files))

  function handleFiles(files: FileList) {
    if (!files.length) return
    previewGrid.innerHTML = ''
    previewGrid.style.display = 'grid'
    document.getElementById('resultsContainer')!.innerHTML = ''
    document.getElementById('resultsContainer')!.style.display = 'none'
    Array.from(files).slice(0, 5).forEach((file, i) => {
      if (!file.type.startsWith('image/')) return
      const url = URL.createObjectURL(file)
      const div = document.createElement('div')
      div.style.position = 'relative'
      div.innerHTML = `<img src="${URL.createObjectURL(file)}" alt="${file.name}" loading="lazy"><button class="slot-btn" onclick="this.parentElement.remove(); checkPreviewEmpty()" aria-label="Eliminar"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg></button>`
      previewGrid.appendChild(div)
    })
    previewGrid.style.display = 'grid'
  }

  window.checkPreviewEmpty = () => { if (previewGrid.children.length === 0) previewGrid.style.display = 'none' }
}

async function identifyImages(files: FileList) {
  const resultsContainer = document.getElementById('resultsContainer')!
  resultsContainer.innerHTML = ''
  resultsContainer.style.display = 'block'
  
  for (const file of Array.from(files).slice(0, 5)) {
    if (!file.type.startsWith('image/')) continue
    const fd = new FormData()
    fd.append('file', file)
    fd.append('top_k', '5')
    const card = document.createElement('div')
    card.className = 'scanner-result-card'
    card.innerHTML = '<div style="padding:20px;text-align:center;color:var(--text-muted)">Identificant...</div>'
    resultsContainer.appendChild(card)
    try {
      const res = await fetch(`http://127.0.0.1:8000/api/identify`, { method: 'POST', body: fd })
      const data = await res.json()
      renderScannerResult(card, data, file)
    } catch (e: any) {
      card.innerHTML = `<div style="padding:20px;color:#c03028">Error: ${e.message}</div>`
    }
  }
}

function renderScannerResult(card: HTMLDivElement, data: any, file: File) {
  const match = data.match
  const url = URL.createObjectURL(file)
  card.innerHTML = `
    <img class="scanner-result-image" src="${url}" alt="Scan">
    <div class="scanner-result-info">
      <div class="scanner-result-name">${match ? match.name : 'No identificada'}</div>
      <div class="scanner-result-meta">
        ${match ? `<span>${match.set?.name} ${match.number}</span>` : ''}
        ${match ? `<span>${match.rarity}</span>` : ''}
        ${data.status ? `<span class="${data.status === 'confident' ? 'stat-trend up' : 'stat-trend down'}">${data.status}</span>` : ''}
      </div>
      <div class="scanner-result-confidence">
        <div class="confidence-bar"><div class="confidence-fill" style="width:${match?.confidence ? match.confidence * 100 : 0}%"></div></div>
        <span class="confidence-value">${match?.confidence ? Math.round(match.confidence * 100) + '%' : '0%'}</span>
      </div>
      <div class="scanner-result-actions">
        <button class="btn btn-primary btn-sm" onclick="addScanToInventory('${data.match?.card_id}')">Afegir a l'inventari</button>
        <button class="btn btn-secondary btn-sm" onclick="this.closest('.scanner-result-card').remove()">Descartar</button>
      </div>
    </div>
  `
}

function addScanToInventory(cardId: string) {
  if (!cardId) return alert('No hi ha card_id')
  alert(`Afegint ${cardId} a l'inventari...`)
}
</script>

<template>
  <div class="module" data-module="scanner">
    <div class="section-header">
      <h2 class="section-title">M03 Smart Scanner</h2>
      <p class="page-subtitle">Puja una foto de la targeta per identificar-la amb pokeum AI</p>
    </div>
    <div style="max-width:720px;">
      <div class="scanner-dropzone" id="dropzone">
        <input type="file" id="fileInput" accept="image/*" capture="environment" multiple class="sr-only">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
        <h3>Arrossega i deixa anar les imatges</h3>
        <p>JPG, PNG, WEBP · Màx 10MB · Múltiples imatges per mode burst</p>
        <button class="btn btn-primary" onclick="document.getElementById('fileInput').click()">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
          Seleccionar fitxers
        </button>
      </div>
      <div class="scanner-preview" id="previewGrid"></div>
      <div class="scanner-results" id="resultsContainer"></div>
    </div>
  </div>
</template>