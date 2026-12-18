<script setup lang="ts">
import { ref } from 'vue'

const settings = ref({
  theme: 'dark',
  language: 'ca',
  notifications: true,
  autoSync: true,
  compactMode: false
})
</script>

<template>
  <div class="module" data-module="settings">
    <div class="section-header">
      <h2 class="section-title">Configuració</h2>
      <p class="page-subtitle">Preferències d'usuari i configuració de l'aplicació</p>
    </div>
    <div style="max-width: 720px;">
      <div class="panel">
        <h3 style="margin:0 0 16px;font-size:16px">Aparença</h3>
        <div class="form-group">
          <label class="form-label">Tema</label>
          <select class="form-select" v-model="settings.theme">
            <option value="dark">Fosc</option>
            <option value="light">Clar</option>
            <option value="auto">Sistema</option>
          </select>
        </div>
        <div class="form-group">
          <label class="form-label">Idioma</label>
          <select class="form-select" v-model="settings.language">
            <option value="ca">Català</option>
            <option value="es">Español</option>
            <option value="en">English</option>
          </select>
        </div>
        <div class="form-group">
          <label class="form-label">Mode compacte</label>
          <label class="form-checkbox">
            <input type="checkbox" v-model="settings.compactMode">
            <span>Mode compacte (més informació per pantalla)</span>
          </label>
        </div>
      </div>

      <div class="panel" style="margin-top:24px">
        <h3 style="margin:0 0 16px;font-size:16px">Notificacions</h3>
        <div class="form-group">
          <label class="form-checkbox">
            <input type="checkbox" v-model="settings.notifications">
            <span>Notificacions push</span>
          </label>
        </div>
        <div class="form-group">
          <label class="form-checkbox">
            <input type="checkbox" v-model="settings.autoSync">
            <span>Sincronització automàtica</span>
          </label>
        </div>
      </div>

      <div class="panel" style="margin-top:24px">
        <h3 style="margin:0 0 16px;font-size:16px">Compte</h3>
        <div class="form-group">
          <label class="form-label">Email</label>
          <input class="form-input" type="email" value="usuari@exemple.com" readonly>
        </div>
        <div class="form-group">
          <label class="form-label">Canviar contrasenya</label>
          <button class="btn btn-secondary" style="width:100%">Canviar</button>
        </div>
      </div>

      <div class="panel" style="margin-top:24px">
        <h3 style="margin:0 0 16px;font-size:16px">Dades i privacitat</h3>
        <div class="form-group">
          <button class="btn btn-secondary" style="width:100%">Descarregar les meves dades</button>
        </div>
        <div class="form-group">
          <button class="btn btn-danger" style="width:100%">Eliminar el meu compte</button>
        </div>
      </div>

      <div class="panel" style="margin-top:24px">
        <h3 style="margin:0 0 16px;font-size:16px">Informació de l'aplicació</h3>
        <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:12px; color:var(--text-muted); font-size:12px;">
          <div><strong>Versió:</strong> 0.1.0</div>
          <div><strong>Build:</strong> TCG-HTML-001</div>
          <div><strong>Backend:</strong> ORIGENS API v0.1.0</div>
          <div><strong>Pokeum:</strong> v0.1.0</div>
        </div>
      </div>
    </div>
  </div>
</template>