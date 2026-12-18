import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import './styles/main.css'

const pinia = createPinia()

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: () => import('./pages/Dashboard.vue') },
    { path: '/catalog', component: () => import('./pages/Catalog.vue') },
    { path: '/inventory', component: () => import('./pages/Inventory.vue') },
    { path: '/scanner', component: () => import('./pages/Scanner.vue') },
    { path: '/albums', component: () => import('./pages/Albums.vue') },
    { path: '/analytics', component: () => import('./pages/Analytics.vue') },
    { path: '/settings', component: () => import('./pages/Settings.vue') },
  ],
})

const app = createApp(App)
app.use(pinia)
app.use(router)
app.mount('#app')