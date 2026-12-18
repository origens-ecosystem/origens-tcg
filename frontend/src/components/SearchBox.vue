<script setup lang="ts">
import { ref, emit } from 'vue'

interface Props {
  placeholder?: string
  value?: string
  onSearch?: (query: string) => void
  onChange?: (value: string) => void
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Cercar...'
})

const query = ref(props.value || '')

function handleInput(e: Event) {
  const value = (e.target as HTMLInputElement).value
  emit('update:value', value)
  props.onChange?.(value)
}

function handleSubmit(e: Event) {
  e.preventDefault()
  const value = (e.target as HTMLFormElement).querySelector('input')?.value || ''
  props.onSearch?.(query.value)
}
</script>

<template>
  <form class="search-box" @submit.prevent="handleSubmit">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
      <circle cx="11" cy="11" r="8"/>
      <line x1="21" y1="21" x2="16.65" y2="16.65"/>
    </svg>
    <input
      type="search"
      :placeholder="placeholder"
      v-model="query"
      @input="handleInput"
      @keyup.enter="$emit('search', query)"
      :aria-label="placeholder"
    />
  </form>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Props {
  placeholder?: string
  value?: string
  onSearch?: (query: string) => void
  onChange?: (value: string) => void
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Cercar...'
})

const query = ref('')

function handleInput(e: Event) {
  const value = (e.target as HTMLInputElement).value
  props.onChange?.(value)
}

function handleSubmit(e: Event) {
  e.preventDefault()
  $emit('search', query.value)
}
</script>

<style scoped>
.search-box {
  position: relative;
  width: 100%;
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
</style>