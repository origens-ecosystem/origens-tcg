<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const searchQuery = ref('')

const search = () => {
  if (searchQuery.value.trim()) {
    router.push('/catalog?search=' + encodeURIComponent(searchQuery.value.trim()))
  }
}
</script>

<template>
  <header class="header">
    <div class="header-left">
      <h1 class="page-title font-pixel">{{ pageTitle }}</h1>
      <p class="page-subtitle">{{ pageSubtitle }}</p>
    </div>

    <div class="header-center">
      <div class="search-box" v-show="showSearch">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        <input type="search" v-model="searchQuery" @keyup.enter="search" placeholder="Cercar targetes, sets, col·leccions..." aria-label="Cerca global" id="searchInput">
      </div>
    </div>

    <div class="header-actions">
      <button class="btn btn-primary" @click="$router.push('/scanner')">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/></svg>
        <span>Escanear</span>
      </button>
      <button class="btn btn-secondary btn-icon" @click="toggleTheme" aria-label="Canviar tema">
        <span id="headerThemeIcon">🌙</span>
      </button>
      <button class="btn btn-secondary btn-icon" @click="toggleSidebar" aria-label="Obrir menú" style="display:none;" id="mobileMenuBtn">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
      </button>
    </div>
  </header>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const router = useRouter()
const route = useRoute()
const searchQuery = ref('')

const pageTitle = computed(() => {
  const titles: Record<string, { title: string; subtitle: string }> = {
    dashboard: { title: 'DASHBOARD', subtitle: 'Gestiona la teva col·lecció Pokémon des d\'un sol lloc' },
    catalog: { title: 'M01 CATÀLEG', subtitle: 'Explora targetes, sets i edicions' },
    inventory: { title: 'M02 INVENTARI', subtitle: 'Gestiona exemplars, quantitats i condicions' },
    scanner: { title: 'M03 SMART SCANNER', subtitle: 'Reconeixement automàtic amb pokeum AI' },
    photos: { title: 'M04 PHOTO STUDIO', subtitle: 'Captura, edició i metadades' },
    physical: { title: 'M05 GESTIÓ FÍSICA', subtitle: 'Ubicacions, moviments i condicions' },
    duplicates: { title: 'M06 DUPLICATS', subtitle: 'Detecció i resolució de duplicats' },
    albums: { title: 'M08 ÀLBUMS VIRTUALS', subtitle: 'Crea i gestiona els teus àlbums personalitzats' },
    analytics: { title: 'M09 ANALÍTICA', subtitle: 'Valoració, tendències i completació' },
    export: { title: 'M10 EXPORT/IMPORT', subtitle: 'CSV, JSON, TCGPlayer, backups' },
    sync: { title: 'M11 MULTIPLATAFORMA', subtitle: 'Sincronització, push i offline' },
    security: { title: 'M12 SEGURETAT', subtitle: 'Autenticació, permisos i auditoria' },
  }
  return route.meta.title || { title: 'ORÍGENS TCG', subtitle: 'Gestiona la teva col·lecció Pokémon' }
})

const showSearch = computed(() => !['dashboard', 'scanner'].includes(route.path.replace('/', '') || 'dashboard'))

const searchQuery = ref('')

const search = () => {
  if (searchQuery.value.trim()) {
    router.push('/catalog?search=' + encodeURIComponent(searchQuery.value.trim()))
  }
}

const toggleTheme = () => {
  const html = document.documentElement
  const current = html.getAttribute('data-theme')
  const next = current === 'dark' ? 'light' : 'dark'
  document.documentElement.setAttribute('data-theme', next)
  localStorage.setItem('theme', next)
}

const toggleSidebar = () => {
  const sidebar = document.getElementById('sidebar')
  const overlay = document.getElementById('sidebarOverlay')
  if (sidebar) sidebar.classList.toggle('open')
  if (overlay) overlay.style.display = sidebar?.classList.contains('open') ? 'block' : 'none'
}
</script>

<template>
  <header class="header">
    <div class="header-left">
      <h1 class="page-title font-pixel">{{ pageTitle?.title || 'ORÍGENS TCG' }}</h1>
      <p class="page-subtitle">{{ pageTitle?.subtitle || '' }}</p>
    </div>

    <div class="header-center">
      <div class="search-box" v-show="showSearch">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        <input type="search" v-model="searchQuery" @keyup.enter="search" :placeholder="showSearch ? 'Cercar targetes, sets, col·leccions...' : ''" aria-label="Cerca global" id="searchInput">
      </div>
    </div>

    <div class="header-actions">
      <button class="btn btn-primary" @click="$router.push('/scanner')">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/></svg>
        <span>Escanear</span>
      </button>
      <button class="btn btn-secondary btn-icon" @click="toggleTheme" aria-label="Canviar tema" id="themeToggleBtn">
        <span id="headerThemeIcon">🌙</span>
      </button>
      <button class="btn btn-secondary btn-icon" @click="toggleSidebar" aria-label="Obrir menú" style="display:none;" id="mobileMenuBtn">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
      </button>
    </div>
  </header>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const router = useRouter()
const route = useRoute()
const searchQuery = ref('')

const pageTitle = computed(() => {
  const titles: Record<string, { title: string; subtitle: string }> = {
    dashboard: { title: 'DASHBOARD', subtitle: 'Gestiona la teva col·lecció Pokémon des d\'un sol lloc' },
    catalog: { title: 'M01 CATÀLEG', subtitle: 'Explora targetes, sets i edicions' },
    inventory: { title: 'M02 INVENTARI', subtitle: 'Gestiona exemplars, quantitats i condicions' },
    scanner: { title: 'M03 SMART SCANNER', subtitle: 'Reconeixement automàtic amb pokeum AI' },
    photos: { title: 'M04 PHOTO STUDIO', subtitle: 'Captura, edició i metadades' },
    physical: { title: 'M05 GESTIÓ FÍSICA', subtitle: 'Ubicacions, moviments i condicions' },
    duplicates: { title: 'M06 DUPLICATS', subtitle: 'Detecció i resolució de duplicats' },
    albums: { title: 'M08 ÀLBUMS VIRTUALS', subtitle: 'Crea i gestiona els teus àlbums personalitzats' },
    analytics: { title: 'M09 ANALÍTICA', subtitle: 'Valoració, tendències i completació' },
    export: { title: 'M10 EXPORT/IMPORT', subtitle: 'CSV, JSON, TCGPlayer, backups' },
    sync: { title: 'M11 MULTIPLATAFORMA', subtitle: 'Sincronització, push i offline' },
    security: { title: 'M12 SEGURETAT', subtitle: 'Autenticació, permisos i auditoria' },
  }
  return route.meta.title || titles[route.path.replace('/', '') || 'dashboard'] || { title: 'ORÍGENS TCG', subtitle: 'Gestiona la teva col·lecció Pokémon' }
})

const showSearch = computed(() => !['dashboard', 'scanner'].includes(route.path.replace('/', '') || 'dashboard'))

const searchQuery = ref('')

const search = () => {
  if (searchQuery.value.trim()) {
    router.push('/catalog?search=' + encodeURIComponent(searchQuery.value.trim()))
  }
}

const toggleTheme = () => {
  const html = document.documentElement
  const current = html.getAttribute('data-theme')
  const next = current === 'dark' ? 'light' : 'dark'
  document.documentElement.setAttribute('data-theme', next)
  localStorage.setItem('theme', next)
}

const toggleSidebar = () => {
  const sidebar = document.getElementById('sidebar')
  const overlay = document.getElementById('sidebarOverlay')
  if (sidebar) sidebar.classList.toggle('open')
  if (overlay) overlay.style.display = sidebar?.classList.contains('open') ? 'block' : 'none'
}
</script>

<style scoped>
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  min-height: var(--header-h);
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border);
  flex-wrap: wrap;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 16px;
}

.page-title {
  font-size: clamp(20px, 3vw, 28px);
  font-weight: 800;
  letter-spacing: -0.5px;
  color: var(--text);
  font-family: 'Press Start 2P', monospace;
  font-size: clamp(14px, 2vw, 20px);
}

.page-subtitle {
  color: var(--text-muted);
  font-size: 12px;
  margin-top: 4px;
}

.header-center {
  flex: 1;
  display: flex;
  justify-content: center;
  max-width: 600px
}

.search-box {
  position: relative;
  width: 100%;
  max-width: 480px
}

.search-box input {
  width: 100%;
  padding: 10px 14px 10px 40px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text);
  font: inherit;
  font-size: 13px;
  transition: var(--transition);
}

.search-box input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}

.search-box input::placeholder {
  color: var(--text-dim);
}

.search-box svg {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 18px;
  height: 18px;
  color: var(--text-dim);
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap
}

@media(max-width:1024px) {
  .header {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }
  .search-box { width: 100% }
  .header-actions { width: 100%; justify-content: space-between; }
  .header-center { display: none }
}
</style>