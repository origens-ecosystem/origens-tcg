<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const collapsed = ref(false)

const modules = [
  { id: 'dashboard', label: 'Dashboard', icon: 'DashboardIcon', code: 'M07' },
  { id: 'catalog', label: 'M01 Catàleg', icon: 'CatalogIcon', code: 'M01' },
  { id: 'inventory', label: 'M02 Inventari', icon: 'InventoryIcon', code: 'M02' },
  { id: 'scanner', label: 'M03 Smart Scanner', icon: 'ScannerIcon', code: 'M03', badge: 'Beta' },
  { id: 'photos', label: 'M04 Photo Studio', icon: 'PhotosIcon', code: 'M04' },
  { id: 'physical', label: 'M05 Gestió Física', icon: 'PhysicalIcon', code: 'M05' },
  { id: 'duplicates', label: 'M06 Duplicats', icon: 'DuplicatesIcon', code: 'M06' },
  { id: 'albums', label: 'M08 Àlbums Virtuals', icon: 'AlbumsIcon', code: 'M08' },
  { id: 'analytics', label: 'M09 Analítica', icon: 'AnalyticsIcon', code: 'M09' },
  { id: 'export', label: 'M10 Export/Import', icon: 'ExportIcon', code: 'M10' },
  { id: 'sync', label: 'M11 Multiplataforma', icon: 'SyncIcon', code: 'M11' },
  { id: 'security', label: 'M12 Seguretat', icon: 'SecurityIcon', code: 'M12' },
]

const icons: Record<string, string> = {
  DashboardIcon: '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
  CatalogIcon: '<rect x="2" y="4" width="20" height="16" rx="2"/><line x1="6" y1="8" x2="18" y2="8"/><line x1="6" y1="12" x2="18" y2="12"/><line x1="6" y1="16" x2="18" y2="16"/>',
  InventoryIcon: '<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/>',
  ScannerIcon: '<polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
  PhotosIcon: '<rect x="2" y="3" width="20" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="4 17 8 13 10 15 14 11 16 17 20 13"/>',
  PhysicalIcon: '<rect x="2" y="3" width="20" height="18" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/>',
  DuplicatesIcon: '<rect x="2" y="2" width="9" height="9" rx="2"/><rect x="13" y="13" width="9" height="9" rx="2"/>',
  AlbumsIcon: '<rect x="2" y="4" width="20" height="16" rx="2"/><line x1="8" y1="8" x2="16" y2="8"/><line x1="8" y1="12" x2="16" y2="12"/><line x1="8" y1="16" x2="16" y2="16"/>',
  AnalyticsIcon: '<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="16"/>',
  ExportIcon: '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/>',
  SyncIcon: '<circle cx="12" cy="12" r="3"/><path d="M12 1v2m0 18v2M4.22 4.22l1.42 1.42m12.72 12.72l1.42 1.42M1 12h2m18 0h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/>',
  SecurityIcon: '<rect x="2" y="3" width="20" height="18" rx="2"/><line x1="8" y1="11" x2="16" y2="11"/><line x1="8" y1="15" x2="16" y2="15"/>',
}

const isActive = (id: string) => route.path === '/' + id || (id === 'dashboard' && route.path === '/')

const navigate = (id: string) => {
  router.push('/' + (id === 'dashboard' ? '' : id))
}

const toggleCollapse = () => {
  collapsed.value = !collapsed.value
}
</script>

<template>
  <aside class="sidebar" :class="{ collapsed }" id="sidebar" role="navigation" aria-label="Navegació principal">
    <div class="brand">
      <div class="brand-mark font-pixel">O</div>
      <div class="brand-text" v-show="!collapsed">
        <span class="brand-name">ORÍGENS TCG</span>
        <span class="brand-tagline">COLLECTION SYSTEM</span>
      </div>
    </div>

    <button class="collapse-btn" @click="toggleCollapse" :aria-expanded="!collapsed" aria-label="Col·lapsar sidebar">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <polyline :points="collapsed ? '9 18 15 12 9 6' : '15 18 9 12 15 6'"/>
      </svg>
      <span id="collapseText" v-show="!collapsed">{{ collapsed ? 'Expandir' : 'Col·lapsar' }}</span>
    </button>

    <nav class="nav-section" aria-label="Mòduls principals">
      <div class="nav-label" v-show="!collapsed">MÒDULS</div>
      <div class="nav-list">
        <button
          v-for="mod in modules"
          :key="mod.id"
          :class="['nav-item', { active: isActive(mod.id) }]"
          @click="navigate(mod.id)"
          :hidden="collapsed && mod.id !== 'dashboard'"
        >
          <span class="nav-icon" v-html="icons[mod.icon]"></span>
          <span class="nav-name" v-show="!collapsed">{{ mod.label }}</span>
          <span v-if="mod.badge && !collapsed" class="nav-badge">{{ mod.badge }}</span>
        </button>
      </div>
    </nav>

    <div class="sidebar-footer">
      <button class="collapse-btn" id="themeToggle" @click="toggleTheme" aria-label="Canviar tema">
        <span id="themeIcon">🌙</span>
        <span id="themeText" v-show="!collapsed">{{ isDark ? 'Mode Fosc' : 'Mode Clar' }}</span>
      </button>
      <div class="version-info font-pixel">v0.1.0 · ORIGENS AI FACTORY</div>
    </div>
  </aside>

  <div class="modal-overlay" id="sidebarOverlay" @click="closeSidebar" style="display:none;"></div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const collapsed = ref(false)
const isDark = ref(true)

const toggleTheme = () => {
  isDark.value = !isDark.value
  document.documentElement.setAttribute('data-theme', isDark.value ? 'dark' : 'light')
  localStorage.setItem('theme', isDark.value ? 'dark' : 'light')
}

const closeSidebar = () => {
  document.getElementById('sidebar')?.classList.remove('open')
  document.getElementById('sidebarOverlay')?.style.setProperty('display', 'none')
}
</script>

<style scoped>
.sidebar {
  background: var(--sidebar);
  border-right: 1px solid var(--border);
  padding: 20px 16px;
  display: flex;
  flex-direction: column;
  gap: 24px;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
  transition: width 0.3s ease;
  z-index: 100;
}

.sidebar.collapsed {
  width: 72px;
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 4px 12px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 8px;
  overflow: hidden;
  white-space: nowrap;
}

.brand-mark {
  width: 44px;
  height: 44px;
  border-radius: 10px;
  background: linear-gradient(135deg, var(--accent), var(--accent-dim));
  display: grid;
  place-items: center;
  color: var(--black);
  font-weight: 900;
  font-size: 18px;
  font-family: 'Press Start 2P', monospace;
  flex-shrink: 0;
  box-shadow: 0 4px 16px var(--accent-glow);
}

.brand-text {
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
  opacity: 1;
  transition: opacity 0.2s;
}

.brand-name {
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 0.5px;
  color: var(--text);
  font-family: 'Press Start 2P', monospace;
  font-size: 10px;
  line-height: 1.2;
}

.brand-tagline {
  font-size: 9px;
  color: var(--text-muted);
  letter-spacing: 1px;
  text-transform: uppercase;
  font-weight: 500;
}

.nav-section {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.nav-label {
  padding: 0 10px 6px;
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 1px;
  color: var(--text-dim);
  text-transform: uppercase;
  opacity: 1;
  transition: opacity 0.2s;
}

.nav-list {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.nav-item {
  width: 100%;
  border: none;
  background: transparent;
  color: var(--text-muted);
  text-align: left;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  gap: 10px;
  font: inherit;
  font-size: 12px;
  font-weight: 500;
  cursor: pointer;
  transition: var(--transition);
  position: relative;
  overflow: hidden;
  white-space: nowrap;
}

.nav-item::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 3px;
  background: var(--accent);
  transform: scaleY(0);
  transition: var(--transition);
}

.nav-item:hover {
  background: var(--surface-hover);
  color: var(--text);
}

.nav-item:hover::before,
.nav-item.active::before {
  transform: scaleY(1);
}

.nav-item.active {
  background: rgba(255,203,5,.12);
  color: var(--accent);
}

.nav-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
  display: grid;
  place-items: center;
}

.nav-badge {
  margin-left: auto;
  background: var(--accent);
  color: var(--black);
  font-size: 9px;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 100px;
}

.sidebar-footer {
  margin-top: auto;
  padding-top: 16px;
  border-top: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.collapse-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 12px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text);
  font: inherit;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  transition: var(--transition);
}

.collapse-btn:hover {
  border-color: var(--accent);
  background: var(--surface-hover);
}

.version-info {
  font-size: 9px;
  color: var(--text-dim);
  text-align: center;
  font-family: 'Press Start 2P', monospace;
  letter-spacing: 0.5px;
}

/* Mobile overlay */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.5);
  backdrop-filter: blur(4px);
  z-index: 150;
  display: none;
  animation: fadeIn 0.2s ease;
}
</style>