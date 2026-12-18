<script setup lang="ts">
import { ref } from 'vue'

const uploadProgress = ref(0)
const uploadedFiles = ref<File[]>([])

function handleFiles(files: FileList) {
  Array.from(files).forEach(file => {
    if (file.type.startsWith('image/')) {
      uploadedFiles.value.push(file)
    }
  })
}

function removeFile(index: number) {
  uploadedFiles.value.splice(index, 1)
}
</script>

<template>
  <div class="module" data-module="photos">
    <div class="section-header">
      <h2 class="section-title">M04 Photo Studio</h2>
      <p class="page-subtitle">Captura, edició i gestió d'imatges de targetes</p>
    </div>
    <div class="empty-state">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="3" width="20" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="4 17 8 13 10 15 14 11 16 17 20 13"/></svg>
      <h3>M04 Photo Studio</h3>
      <p>Captura, edició batch, metadades, perspectives. En desenvolupament.</p>
      <div style="margin-top:24px; display:flex; gap:12px; flex-wrap:wrap; justify-content:center;">
        <button class="btn btn-primary"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="4 17 8 13 10 15 14 11 16 17 20 13"/></svg> Prendre foto</button>
        <button class="btn btn-secondary"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg> Pujar imatges</button>
      </div>
    </div>
  </div>
</template>