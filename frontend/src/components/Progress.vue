<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  value: number
  max?: number
  size?: 'sm' | 'md' | 'lg'
  variant?: 'default' | 'success' | 'warning' | 'danger' | 'info'
  showLabel?: boolean
  label?: string
  striped?: boolean
  animated?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  max: 100,
  variant: 'default',
  showLabel: false,
  striped: false,
  animated: false
})

const percentage = computed(() => Math.min(100, Math.max(0, (props.value / props.max) * 100)))

const variantClass = computed(() => ({
  'progress-default': props.variant === 'default',
  'progress-success': props.variant === 'success',
  'progress-warning': props.variant === 'warning',
  'progress-danger': props.variant === 'danger',
  'progress-info': props.variant === 'info'
})
</script>

<template>
  <div class="progress" :class="[variantClass, { striped: striped, animated: animated }]" role="progressbar" :aria-valuenow="value" :aria-valuemax="max" :aria-valuemin="0" :aria-label="label">
    <div class="progress-bar" :style="{ width: percentage + '%' }" :class="{ striped, animated }">
      <span v-if="showLabel" class="progress-label">{{ label || percentage.toFixed(0) + '%' }}</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  value: number
  max?: number
  size?: 'sm' | 'md' | 'lg'
  variant?: 'default' | 'success' | 'warning' | 'danger' | 'info'
  showLabel?: boolean
  label?: string
  striped?: boolean
  animated?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  max: 100,
  variant: 'default',
  showLabel: false,
  striped: false,
  animated: false
})

const percentage = computed(() => Math.min(100, Math.max(0, (props.value / props.max) * 100)))
</script>

<style scoped>
.progress {
  height: 8px;
  background: var(--bg-elevated);
  border-radius: 100px;
  overflow: hidden;
  width: 100%;
}

.progress-sm { height: 4px; }
.progress-md { height: 8px; }
.progress-lg { height: 12px; }

.progress-bar {
  height: 100%;
  border-radius: inherit;
  transition: width 0.3s ease, background 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding-right: 8px;
  color: var(--black);
  font-size: 10px;
  font-weight: 700;
  font-family: 'Press Start 2P', monospace;
  font-size: 8px;
  line-height: 1;
}

.progress-default { background: var(--accent); }
.progress-success { background: var(--grass); }
.progress-warning { background: var(--accent); }
.progress-danger { background: #c03028; }
.progress-info { background: var(--water); }

.progress-striped .progress-bar {
  background-image: linear-gradient(
    45deg,
    rgba(255,255,255,.15) 25%,
    transparent 25%,
    transparent 50%,
    rgba(255,255,255,.15) 50%,
    rgba(255,255,255,.15) 75%,
    transparent 75%,
    transparent
  );
  background-size: 1rem 1rem;
}

.progress-animated .progress-bar {
  animation: progress-bar-stripes 1s linear infinite;
}

@keyframes progress-bar-stripes {
  0% { background-position: 1rem 0; }
  to { background-position: 0 0; }
}
</style>