<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { apiFetch, pokeumFetch } from '@/services/api'
import type { HealthResponse, AnalyticsSummary } from '@/types/api'

const stats = ref({
  cards: 0,
  items: 0,
  value: 0,
  duplicates: 0,
  cardsTrend: '',
  itemsTrend: '',
  valueTrend: '',
  duplicatesTrend: '',
})

async function loadDashboard() {
  try {
    const [analytics, health] = await Promise.allSettled([
      apiFetch('/analytics/summary'),
      apiFetch('/health')
    ])
    
    if (analytics.status === 'fulfilled') {
      renderDashboardStats(analytics.value)
    }
  } catch (e) { console.warn('Dashboard load failed:', e); }
}

function renderDashboardStats(data: AnalyticsSummary) {
  const fmt = (n: number) => n?.toLocaleString?.('ca-ES') ?? '—'
  const eur = (n: number) => n ? new Intl.NumberFormat('ca-ES', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 }).format(n) : '—'
  
  stats.value.cards = data.total_cards_catalog ?? data.total_cards ?? 0
  stats.value.items = data.total_inventory_items ?? data.total_items ?? 0
  stats.value.value = eur(data.total_collection_value ?? data.total_value ?? 0)
  stats.value.duplicates = data.duplicate_groups ?? data.duplicates ?? 0
  
  const v30 = data.value_change_30d
  const trend = v30 ? (v30 > 0 ? '+' + v30.toFixed(1) + '%' : v30.toFixed(1) + '%') : '—'
  stats.value.cardsTrend = trend
  stats.value.valueTrend = trend
  stats.value.itemsTrend = '—'
  stats.value.duplicatesTrend = '—'
  
  // Module progress
  ;['Catalog','Inventory','Scanner','Photos','Physical','Duplicates','Dashboard','Albums','Analytics','Export','Sync','Security'].forEach(m => {
    const el = document.getElementById('prog' + m)
    if (el) el.textContent = m === 'Dashboard' ? '100' : '0'
  })
}

onMounted(() => {
  loadDashboard()
})
</script>

<template>
  <div class="module" data-module="dashboard">
    <div class="section-header">
      <h2 class="section-title">Centre de Control</h2>
    </div>
    
    <div class="stats-grid" id="dashboardStats">
      <article class="stat-card">
        <div class="stat-label">Targetes al Catàleg</div>
        <div class="stat-value">{{ stats.cards.toLocaleString('ca-ES') }}</div>
        <div class="stat-trend"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 6 13.5 15.5 8.5 10.5"/></svg><span>{{ stats.cardsTrend }}</span></div>
      </article>
      <article class="stat-card">
        <div class="stat-label">Exemplars a l'Inventari</div>
        <div class="stat-value">{{ stats.items.toLocaleString('ca-ES') }}</div>
        <div class="stat-trend"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 6 13.5 15.5 8.5 10.5"/></svg><span>{{ stats.itemsTrend }}</span></div>
      </article>
      <article class="stat-card">
        <div class="stat-label">Valor Total Col·lecció</div>
        <div class="stat-value">{{ stats.value }}</div>
        <div class="stat-trend"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 6 13.5 15.5 8.5 10.5"/></svg><span>{{ stats.valueTrend }}</span></div>
      </article>
      <article class="stat-card">
        <div class="stat-label">Duplicats Detectats</div>
        <div class="stat-value">{{ stats.duplicates }}</div>
        <div class="stat-trend"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 6 13.5 15.5 8.5 10.5"/></svg><span>{{ stats.duplicatesTrend }}</span></div>
      </article>
    </div>

    <div class="section-header"><h2 class="section-title">Els teus Mòduls</h2></div>
    <div class="module-grid">
      <article class="module-card" style="--module-color: var(--fire);" @click="$router.push('/catalog')">
        <div class="module-head">
          <div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="6" y1="8" x2="18" y2="8"/><line x1="6" y1="12" x2="18" y2="12"/><line x1="6" y1="16" x2="18" y2="16"/></svg></div>
          <span class="module-status">Actiu</span>
        </div>
        <h3>M01 Catàleg i Coneixement</h3>
        <p>Explora sets, targetes, rareses i edicions. Connectat a TCGdex i pokeum.</p>
        <div class="module-footer"><span class="module-progress"><span id="progCatalog">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--water);" @click="$router.push('/inventory')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M02 Inventari i Col·leccions</h3>
        <p>Gestiona exemplars, quantitats, condicions, ubicacions i preus.</p>
        <div class="module-footer"><span class="module-progress"><span id="progInventory">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--grass);" @click="$router.push('/scanner')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/></svg></div><span class="module-status">Beta</span></div>
        <h3>M03 Smart Scanner</h3>
        <p>Reconeixement automàtic per càmera. Pokeum + pokeum AI.</p>
        <div class="module-footer"><span class="module-progress"><span id="progScanner">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--electric);" @click="$router.push('/photos')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="4 17 8 13 10 15 14 11 16 17 20 13"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M04 Photo Studio</h3>
        <p>Captura, edició, batch processing i metadades EXIF.</p>
        <div class="module-footer"><span class="module-progress"><span id="progPhotos">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--fighting);" @click="$router.push('/physical')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="18" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M05 Gestió Física</h3>
        <p>Ubicacions, moviments, condicions, binders, caixes, safes.</p>
        <div class="module-footer"><span class="module-progress"><span id="progPhysical">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--psychic);" @click="$router.push('/duplicates')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="9" height="9" rx="2"/><rect x="13" y="13" width="9" height="9" rx="2"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M06 Duplicats</h3>
        <p>Detecció automàtica, agrupació, resolució merge/keep/sell.</p>
        <div class="module-footer"><span class="module-progress"><span id="progDuplicates">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--dragon);">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="16"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M07 Dashboard</h3>
        <p>Vista global, mètriques, activitat recent, alertes.</p>
        <div class="module-footer"><span class="module-progress"><span id="progDashboard">100</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--fairy);" @click="$router.push('/albums')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="8" y1="8" x2="16" y2="8"/><line x1="8" y1="12" x2="16" y2="12"/><line x1="8" y1="16" x2="16" y2="16"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M08 Àlbums Virtuals</h3>
        <p>Pàgines de 9 slots, drag & drop, col·leccions temàtiques.</        <div class="module-footer"><span class="module-progress"><span id="progAlbums">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--dark);" @click="$router.push('/analytics')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M09 Analítica</h3>
        <p>Valoració, tendències, completació sets, top gainers/losers.</        <div class="module-footer"><span class="module-progress"><span id="progAnalytics">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--steel);" @click="$router.push('/export')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M10 Export/Import</h3>
        <p>CSV, JSON, TCGPlayer, Cardmarket, backups encriptats.</        <div class="module-footer"><span class="module-progress"><span id="progExport">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: var(--ghost);" @click="$router.push('/sync')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 1v2m0 18v2M4.22 4.22l1.42 1.42m12.72 12.72l1.42 1.42M1 12h2m18 0h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M11 Multiplataforma</h3>
        <p>Sync Web/Android, push notifications, cua offline.</        <div class="module-footer"><span class="module-progress"><span id="progSync">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
      
      <article class="module-card" style="--module-color: #c03028;" @click="$router.push('/security')">
        <div class="module-head"><div class="module-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="18" rx="2"/><line x1="8" y1="11" x2="16" y2="11"/><line x1="8" y1="15" x2="16" y2="15"/></svg></div><span class="module-status">Actiu</span></div>
        <h3>M12 Seguretat</h3>
        <p>JWT Auth, RBAC, 2FA, logs d'accés.</p>
        <div class="module-footer"><span class="module-progress"><span id="progSecurity">0</span>% complet</span><svg class="module-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>
      </article>
    </div>
  </div>
</template>