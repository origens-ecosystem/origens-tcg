<script setup lang="ts">
import { ref, watch, onMounted, onUnmounted } from 'vue'

interface Props {
  options: Array<{ value: string; label: string }>
  value?: string
  placeholder?: string
  disabled?: boolean
  searchable?: boolean
}

interface Props {
  options: Array<{ value: string; label: string }>
  value?: string
  placeholder?: string
  disabled?: boolean
  searchable?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Seleccionar...',
  disabled: false,
  searchable: false
})

const open = ref(false)
const searchQuery = ref('')
const selectedOption = ref(null)
const dropdownRef = ref<HTMLElement | null>(null)

const filteredOptions = computed(() => {
  if (!props.searchable || !searchQuery.value) return props.options
  const query = searchQuery.value.toLowerCase()
  return props.options.filter(opt =>
    opt.label.toLowerCase().includes(query) || opt.value.toLowerCase().includes(query)
  )
}

function toggle() {
  if (props.disabled) return
  open.value = !open.value
}

function select(option: { value: string; label: string }) {
  emit('update:value', option.value)
  open.value = false
}

function handleClickOutside(e: Event) {
  if (dropdownRef.value && !dropdownRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})

watch(() => props.value, (val) => {
  const opt = props.options.find(o => o.value === val)
  if (opt) selectedOption.value = opt
})
</script>

<template>
  <div class="dropdown" :class="{ open }" ref="dropdownRef">
    <button
      class="dropdown-trigger"
      :class="{ open, disabled: disabled }"
      @click="toggle"
      :disabled="disabled"
      :aria-expanded="open"
      :aria-haspopup="listbox"
      :aria-label="placeholder"
    >
      <span class="dropdown-label">{{ selectedOption?.label || placeholder }}</span>
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <polyline :points="open ? '18 15 12 9 6 15' : '6 9 12 15 18 9'"/>
      </svg>
    </button>

    <div class="dropdown-menu" v-show="open" role="listbox" aria-label="placeholder">
      <div v-if="searchable" class="dropdown-search">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        <input type="search" v-model="searchQuery" :placeholder="'Cercar ' + placeholder" aria-label="Filtrar opcions">
      </div>
      <div class="dropdown-options" role="listbox">
        <div
          v-for="option in filteredOptions"
          :key="option.value"
          class="dropdown-option"
          :class="{ selected: option.value === value }"
          role="option"
          :aria-selected="option.value === value"
          @click="select(option)"
        >
          {{ option.label }}
        </div>
        <div v-if="filteredOptions.length === 0" class="dropdown-empty">
          Cap resultat per "{{ searchQuery }}"
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'

interface Props {
  options: Array<{ value: string; label: string }>
  value?: string
  placeholder?: string
  disabled?: boolean
  searchable?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Seleccionar...',
  disabled: false,
  searchable: false
})

const emit = defineEmits(['update:value'])
const open = ref(false)
const searchQuery = ref('')
const dropdownRef = ref<HTMLElement | null>(null)

const filteredOptions = computed(() => {
  if (!props.searchable || !searchQuery.value) return props.options
  const query = searchQuery.value.toLowerCase()
  return props.options.filter(opt =>
    opt.label.toLowerCase().includes(searchQuery.value) || opt.value.toLowerCase().includes(searchQuery.value)
  )
})

function toggle() {
  if (props.disabled) return
  open.value = !open.value
}

function select(option: { value: string; label: string }) {
  emit('update:value', option.value)
  open.value = false
}

function handleClickOutside(e: Event) {
  if (dropdownRef.value && !dropdownRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<style scoped>
.dropdown {
  position: relative;
  display: inline-block;
  width: 100%;
}

.dropdown-trigger {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text);
  font: inherit;
  font-size: 13px;
  cursor: pointer;
  transition: var(--transition);
}

.dropdown-trigger:hover:not(:disabled) {
  border-color: var(--accent);
}

.dropdown-trigger:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.dropdown-menu {
  position: absolute;
  top: calc(100% + 4px);
  left: 0;
  right: 0;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  box-shadow: var(--shadow-lg);
  z-index: 100;
  max-height: 300px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.dropdown-search {
  padding: 10px;
  border-bottom: 1px solid var(--border);
}

.dropdown-search input {
  width: 100%;
  padding: 8px 12px 8px 36px;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text);
  font: inherit;
  font-size: 12px;
}

.dropdown-search input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}

.dropdown-search svg {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 16px;
  height: 16px;
  color: var(--text-dim);
}

.dropdown-options {
  flex: 1;
  overflow-y: auto;
  max-height: 200px;
}

.dropdown-option {
  padding: 10px 14px;
  font-size: 13px;
  color: var(--text);
  cursor: pointer;
  transition: var(--transition);
}

.dropdown-option:hover,
.dropdown-option.selected {
  background: var(--surface-hover);
  color: var(--accent);
}

.dropdown-empty {
  padding: 16px;
  text-align: center;
  color: var(--text-muted);
  font-size: 12px;
}
</style>