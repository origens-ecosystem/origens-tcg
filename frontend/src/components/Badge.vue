<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  label: string
  variant?: 'default' | 'success' | 'warning' | 'danger' | 'info' | 'primary'
  size?: 'sm' | 'md' | 'lg'
  dot?: boolean
  removable?: boolean
  onRemove?: () => void
}

const props = withDefaults(defineProps<Props>(), {
  size: 'md',
  dot: false
})

const classes = computed(() => [
  'badge',
  `badge-${props.variant}`,
  `badge-${props.size}`,
  { 'badge-dot': props.dot }
])

function handleRemove(e: Event) {
  e.stopPropagation()
  emit('remove')
}
</script>

<template>
  <span :class="classes">
    <span v-if="dot" class="badge-dot"></span>
    <span class="badge-label">{{ label }}</span>
    <button
      v-if="removable"
      class="badge-remove"
      @click="handleRemove"
      aria-label="Eliminar"
    >
      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
      </svg>
    </button>
  </span>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  label: string
  variant?: 'default' | 'success' | 'warning' | 'danger' | 'info' | 'primary'
  size?: 'sm' | 'md' | 'lg'
  dot?: boolean
  removable?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  size: 'md',
  dot: false
})

const emit = defineEmits<{
  (e: 'remove'): void
}>()

const classes = computed(() => [
  'badge',
  `badge-${props.variant}`,
  `badge-${props.size}`,
  { 'badge-dot': props.dot }
])

function handleRemove(e: Event) {
  e.stopPropagation()
  $emit('remove')
}
</script>

<style scoped>
.badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: 100px;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  white-space: nowrap;
}

.badge-sm { padding: 2px 7px; font-size: 9px; }
.badge-md { padding: 4px 10px; font-size: 11px; }
.badge-lg { padding: 6px 14px; font-size: 12px; }

.badge-default { background: var(--surface2); color: var(--text); border: 1px solid var(--border); }
.badge-primary { background: var(--accent); color: var(--black); }
.badge-success { background: rgba(120, 200, 80, 0.15); color: var(--grass); border: 1px solid rgba(120, 200, 80, 0.3); }
.badge-warning { background: rgba(255, 203, 5, 0.15); color: var(--accent); border: 1px solid rgba(255, 203, 5, 0.3); }
.badge-danger { background: rgba(220, 60, 60, 0.15); color: #dc3c3c; border: 1px solid rgba(220, 60, 60, 0.3); }
.badge-info { background: rgba(104, 144, 240, 0.15); color: var(--water); border: 1px solid rgba(104, 144, 240, 0.3); }

.badge-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
  flex-shrink: 0;
}

.badge-sm { padding: 2px 7px; font-size: 9px; }
.badge-md { padding: 4px 10px; font-size: 11px; }
.badge-lg { padding: 6px 14px; font-size: 12px; }
</style>