<script setup lang="ts">
import { ref } from 'vue'
</script>

<template>
  <div class="module" data-module="physical">
    <div class="section-header">
      <h2 class="section-title">M05 Gestió Física</h2>
      <p class="page-subtitle">Ubicacions, moviments, condicions, binders, caixes, safes</p>
    </div>
    <div class="empty-state">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="3" width="20" height="18" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>
      <h3>M05 Gestió Física</h3>
      <p>Binders, caixes, safes, moviments, condicions. En desenvolupament.</p>
      <div style="margin-top:24px; display:flex; gap:12px; flex-wrap:wrap; justify-content:center;">
        <button class="btn btn-primary"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="18" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg> Nova ubicació</button>
        <button class="btn btn-secondary"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="9" height="9" rx="2"/><rect x="13" y="13" width="9" height="9" rx="2"/></svg> Registrar moviment</button>
      </div>
    </div>
  </div>
</template>