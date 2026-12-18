<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'

interface Props {
  options: Array<{ value: string; label: string; disabled?: boolean }>
  modelValue?: string
  placeholder?: string
  disabled?: boolean
  searchable?: boolean
  clearable?: boolean
  multiple?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Seleccionar...',
  disabled: false,
  searchable: false,
  clearable: false,
  multiple: false
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string | string[]): void
  (e: 'change', value: string | string[]): void
}>()

const open = ref(false)
const searchQuery = ref('')
const dropdownRef = ref<HTMLElement | null>(null)
const triggerRef = ref<HTMLElement | null>(null)

const isMultiple = computed(() => props.multiple)
const displayValue = computed(() => {
  if (!props.modelValue) return props.placeholder || 'Seleccionar...'
  if (props.multiple) {
    const selected = props.options.filter(o => (props.modelValue as string[]).includes(o.value))
    return selected.map(o => o.label).join(', ')
  }
  const opt = props.options.find(o => o.value === props.modelValue)
  return opt?.label || props.modelValue
})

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

function select(option: { value: string; label: string; disabled?: boolean }) {
  if (option.disabled) return
  if (props.multiple) {
    const current = (props.modelValue as string[]) || []
    const idx = current.indexOf(option.value)
    if (idx > -1) {
      $emit('update:modelValue', current.filter(v => v !== option.value))
    } else {
      $emit('update:modelValue', [...current, option.value])
    }
  } else {
    $emit('update:modelValue', option.value)
    open.value = false
  }
}

function isSelected(option: { value: string }) {
  if (props.multiple) {
    return (props.modelValue as string[]).includes(option.value)
  }
  return props.modelValue === option.value
}

function clear() {
  $emit('update:modelValue', props.multiple ? [] : '')
  open.value = false
}

function handleClickOutside(e: Event) {
  if (dropdownRef.value && !dropdownRef.value.contains(e.target as Node) &&
      triggerRef.value && !triggerRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

function handleKeydown(e: KeyboardEvent) {
  if (!open.value) return
  if (e.key === 'Escape') open.value = false
  if (e.key === 'Enter') {
    const focused = document.activeElement as HTMLElement
    if (focused.classList.contains('dropdown-option')) {
      focused.click()
    }
  }
  if (e.key === 'ArrowDown') {
    e.preventDefault()
    focusNextOption(1)
  }
  if (e.key === 'ArrowUp') {
    e.preventDefault()
    focusNextOption(-1)
  }
}

function focusNextOption(direction: number) {
  const options = dropdownRef.value?.querySelectorAll('.dropdown-option:not(.disabled)')
  if (!options.length) return
  const current = document.activeElement as HTMLElement
  const currentIndex = Array.from(options).findIndex(el => el === document.activeElement)
  const nextIndex = (currentIndex + direction + options.length) % options.length
  ;(options[nextIndex] as HTMLElement).focus()
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
  document.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
  document.removeEventListener('keydown', handleKeydown)
})
</script>

<template>
  <div class="select" :class="{ open, disabled, multiple }" ref="dropdownRef">
    <button
      ref="triggerRef"
      type="button"
      class="select-trigger"
      :class="{ open, disabled, multiple, focused }"
      :disabled="disabled"
      @click="toggle"
      @keydown="handleKeydown"
      :aria-expanded="open"
      :aria-haspopup="listbox"
      :aria-label="placeholder"
    >
      <span class="select-value">{{ displayValue }}</span>
      <span class="select-clear" v-if="clearable && modelValue && !disabled" @click.stop="clear">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
        </svg>
      </span>
      <svg class="select-arrow" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <polyline :points="open ? '18 15 12 9 6 15' : '6 9 12 15 18 9'"/>
      </svg>
    </button>

    <Transition name="dropdown-fade">
      <div v-show="open" class="select-dropdown" role="listbox" aria-label="placeholder">
        <div v-if="searchable" class="select-search">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" v-model="searchQuery" :placeholder="'Cercar ' + placeholder" aria-label="Filtrar opcions">
        </div>
        <div class="select-options" role="listbox" aria-label="placeholder">
          <div
            v-for="option in filteredOptions"
            :key="option.value"
            class="select-option"
            :class="{ selected: isSelected(option), disabled: option.disabled }"
            role="option"
            :aria-selected="isSelected(option)"
            :aria-disabled="option.disabled"
            @click="select(option)"
            tabindex="-1"
          >
            {{ option.label }}
          </div>
          <div v-if="filteredOptions.length === 0" class="select-empty">
            Cap resultat per "{{ searchQuery }}"
          </div>
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'

interface Props {
  options: Array<{ value: string; label: string; disabled?: boolean }>
  modelValue?: string | string[]
  placeholder?: string
  disabled?: boolean
  searchable?: boolean
  clearable?: boolean
  multiple?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Seleccionar...',
  disabled: false,
  searchable: false,
  clearable: false,
  multiple: false
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string | string[]): void
  (e: 'change', value: string | string[]): void
}>()

const open = ref(false)
const searchQuery = ref('')
const dropdownRef = ref<HTMLElement | null>(null)
const triggerRef = ref<HTMLElement | null>(null)

const isMultiple = computed(() => props.multiple)

const displayValue = computed(() => {
  if (!props.modelValue) return props.placeholder || 'Seleccionar...'
  if (props.multiple) {
    const selected = props.options.filter(o => (props.modelValue as string[]).includes(o.value))
    return selected.map(o => o.label).join(', ')
  }
  const opt = props.options.find(o => o.value === props.modelValue)
  return opt?.label || props.modelValue
}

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

function select(option: { value: string; label: string; disabled?: boolean }) {
  if (option.disabled) return
  if (props.multiple) {
    const current = (props.modelValue as string[]) || []
    const idx = current.indexOf(option.value)
    if (idx > -1) {
      $emit('update:modelValue', current.filter(v => v !== option.value))
    } else {
      $emit('update:modelValue', [...current, option.value])
    }
  } else {
    $emit('update:modelValue', option.value)
    open.value = false
  }
}

function isSelected(option: { value: string }) {
  if (props.multiple) {
    return (props.modelValue as string[]).includes(option.value)
  }
  return props.modelValue === option.value
}

function clear() {
  $emit('update:modelValue', props.multiple ? [] : '')
  open.value = false
}

function handleClickOutside(e: Event) {
  if (dropdownRef.value && !dropdownRef.value.contains(e.target as Node) &&
      triggerRef.value && !triggerRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

function handleKeydown(e: KeyboardEvent) {
  if (!open.value) return
  if (e.key === 'Escape') open.value = false
  if (e.key === 'Enter') {
    const focused = document.activeElement as HTMLElement
    if (focused.classList.contains('dropdown-option')) {
      focused.click()
    }
  }
  if (e.key === 'ArrowDown') {
    e.preventDefault()
    focusNextOption(1)
  }
  if (e.key === 'ArrowUp') {
    e.preventDefault()
    focusNextOption(-1)
  }
}

function focusNextOption(direction: number) {
  const options = dropdownRef.value?.querySelectorAll('.select-option:not(.disabled)')
  if (!options.length) return
  const current = document.activeElement as HTMLElement
  const currentIndex = Array.from(options).findIndex(el => el === document.activeElement)
  const nextIndex = (currentIndex + direction + options.length) % options.length
  ;(options[nextIndex] as HTMLElement).focus()
}

function handleClickOutside(e: Event) {
  if (dropdownRef.value && !dropdownRef.value.contains(e.target as Node) &&
      triggerRef.value && !triggerRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

function handleKeydown(e: KeyboardEvent) {
  if (!open.value) return
  if (e.key === 'Escape') open.value = false
  if (e.key === 'Enter') {
    const focused = document.activeElement as HTMLElement
    if (focused.classList.contains('select-option')) {
      focused.click()
    }
  }
  if (e.key === 'ArrowDown') {
    e.preventDefault()
    focusNextOption(1)
  }
  if (e.key === 'ArrowUp') {
    e.preventDefault()
    focusNextOption(-1)
  }
}

function focusNextOption(direction: number) {
  const options = dropdownRef.value?.querySelectorAll('.select-option:not(.disabled)')
  if (!options.length) return
  const current = document.activeElement as HTMLElement
  const currentIndex = Array.from(options).findIndex(el => el === document.activeElement)
  const nextIndex = (currentIndex + direction + options.length) % options.length
  ;(options[nextIndex] as HTMLElement).focus()
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
  document.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
  document.removeEventListener('keydown', handleKeydown)
})
</script>

<style scoped>
.select {
  position: relative;
  display: inline-block;
  width: 100%;
}

.select-trigger {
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

.select-trigger:hover:not(:disabled) {
  border-color: var(--accent);
}

.select-trigger:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.select-trigger.focused {
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}

.select-value {
  flex: 1;
  text-align: left;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.select-clear {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text-muted);
  cursor: pointer;
  transition: var(--transition);
}

.select-clear:hover {
  background: var(--surface-hover);
  color: var(--text);
  border-color: var(--accent);
}

.select-arrow {
  width: 18px;
  height: 18px;
  color: var(--text-muted);
  transition: transform var(--transition);
  flex-shrink: 0;
}

.open .select-arrow {
  transform: rotate(180deg);
}

.select-dropdown {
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

.select-search {
  padding: 10px;
  border-bottom: 1px solid var(--border);
}

.select-search input {
  width: 100%;
  padding: 8px 12px 8px 36px;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text);
  font: inherit;
  font-size: 12px;
}

.select-search input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}

.select-search svg {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 16px;
  height: 16px;
  color: var(--text-dim);
}

.select-options {
  flex: 1;
  overflow-y: auto;
  max-height: 200px;
}

.select-option {
  padding: 10px 14px;
  font-size: 13px;
  color: var(--text);
  cursor: pointer;
  transition: var(--transition);
}

.select-option:hover,
.select-option.selected {
  background: var(--surface-hover);
  color: var(--accent);
}

.select-option.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.select-empty {
  padding: 16px;
  text-align: center;
  color: var(--text-muted);
  font-size: 12px;
}

.dropdown-fade-enter-active,
.dropdown-fade-leave-active {
  transition: opacity 0.15s ease, transform 0.15s ease;
}

.dropdown-fade-enter-from,
.dropdown-fade-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}

.dropdown-fade-enter-to,
.dropdown-fade-leave-from {
  opacity: 1;
  transform: translateY(0);
}
</style>