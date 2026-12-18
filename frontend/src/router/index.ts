import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'dashboard',
    component: () => import('@/pages/Dashboard.vue'),
    meta: { title: 'Dashboard' }
  },
  {
    path: '/catalog',
    name: 'catalog',
    component: () => import('@/pages/Catalog.vue'),
    meta: { title: 'Catàleg' }
  },
  {
    path: '/inventory',
    name: 'inventory',
    component: () => import('@/pages/Inventory.vue'),
    meta: { title: 'Inventari' }
  },
  {
    path: '/scanner',
    name: 'scanner',
    component: () => import('@/pages/Scanner.vue'),
    meta: { title: 'Smart Scanner' }
  },
  {
    path: '/photos',
    name: 'photos',
    component: () => import('@/pages/Photos.vue'),
    meta: { title: 'Photo Studio' }
  },
  {
    path: '/physical',
    name: 'physical',
    component: () => import('@/pages/Physical.vue'),
    meta: { title: 'Gestió Física' }
  },
  {
    path: '/duplicates',
    name: 'duplicates',
    component: () => import('@/pages/Duplicates.vue'),
    meta: { title: 'Duplicats' }
  },
  {
    path: '/albums',
    name: 'albums',
    component: () => import('@/pages/Albums.vue'),
    meta: { title: 'Àlbums' }
  },
  {
    path: '/analytics',
    name: 'analytics',
    component: () => import('@/pages/Analytics.vue'),
    meta: { title: 'Analítica' }
  },
  {
    path: '/export',
    name: 'export',
    component: () => import('@/pages/Export.vue'),
    meta: { title: 'Export/Import' }
  },
  {
    path: '/sync',
    name: 'sync',
    component: () => import('@/pages/Sync.vue'),
    meta: { title: 'Multiplataforma' }
  },
  {
    path: '/security',
    name: 'security',
    component: () => import('@/pages/Security.vue'),
    meta: { title: 'Seguretat' }
  },
  {
    path: '/settings',
    name: 'settings',
    component: () => import('@/pages/Settings.vue'),
    meta: { title: 'Configuració' }
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    } else {
      return { top: 0 }
    }
  }
})

// Navigation guards
router.beforeEach((to, from, next) => {
  // Update document title
  document.title = `${to.meta.title || 'ORÍGENS TCG'} | ORÍGENS TCG`
  next()
})

export default router