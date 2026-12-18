<script setup lang="ts">
import { RouterView } from 'vue-router'
import Sidebar from '@/components/Sidebar.vue'
import Header from '@/components/Header.vue'
import ToastContainer from '@/components/ToastContainer.vue'

const currentYear = new Date().getFullYear()
</script>

<template>
  <div class="app">
    <Sidebar />
    <main class="main">
      <Header />
      <section id="app-content" aria-live="polite">
        <RouterView />
      </section>
    </main>
    <ToastContainer />
    <footer class="footer">
      ORÍGENS TCG · LOCAL APPLICATION · V1.0
      <br>
      HTML5 · CSS3 · JAVASCRIPT · {{ currentYear }}
    </footer>
  </div>
</template>

<style scoped>
.app {
  display: grid;
  grid-template-columns: 258px minmax(0,1fr);
  min-height: 100vh;
}

.main {
  min-width: 0;
  padding: 0 34px 40px;
}

.footer {
  padding: 28px 0 0;
  color: var(--muted);
  font-size: 10px;
  text-align: center;
}

@media(max-width:1024px) {
  .app {
    grid-template-columns: 1fr;
  }
  .main {
    padding: 0 16px 32px;
  }
}
</style>