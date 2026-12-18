<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  variant?: 'text' | 'card' | 'avatar' | 'button' | 'table'
  lines?: number
  animated?: boolean
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'text',
  lines: 3,
  animated: true
})

const classes = computed(() => [
  'skeleton',
  `skeleton-${props.variant}`,
  { 'skeleton-animated': props.animated },
  props.class || ''
])
</script>

<template>
  <div :class="classes" v-if="variant === 'text'">
    <div class="skeleton-line" v-for="i in lines" :key="i" :style="{ width: widthForLine(i) }"></div>
  </div>
  <div v-else-if="variant === 'card'" class="skeleton-card">
    <div class="skeleton-image"></div>
    <div class="skeleton-content">
      <div class="skeleton-line" style="width: 70%"></div>
      <div class="skeleton-line" style="width: 50%"></div>
      <div class="skeleton-line" style="width: 40%"></div>
    </div>
  <div v-else-if="variant === 'avatar'" class="skeleton-avatar"></div>
  <div v-else-if="variant === 'button'" class="skeleton-button"></div>
  <div v-else-if="variant === 'table'" class="skeleton-table">
    <div class="skeleton-row" v-for="i in 5" :key="i">
      <div class="skeleton-cell" v-for="j in 4" :key="j"></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Props {
  variant?: 'text' | 'card' | 'avatar' | 'button' | 'table'
  lines?: number
  animated?: boolean
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'text',
  lines: 3,
  animated: true
})
</script>

<style scoped>
.skeleton {
  background: linear-gradient(
    90deg,
    var(--surface) 25%,
    var(--surface-hover) 50%,
    var(--surface) 75%
  );
  background-size: 200% 100%;
  border-radius: var(--radius-sm);
  overflow: hidden;
}

.skeleton-animated {
  animation: shimmer 1.5s ease-in-out infinite;
}

@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

.skeleton-text {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.skeleton-line {
  height: 12px;
  border-radius: var(--radius-sm);
}

.skeleton-card {
  display: flex;
  flex-direction: column;
  gap: 12px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 16px;
}

.skeleton-image {
  aspect-ratio: 3/4;
  border-radius: var(--radius-sm);
}

.skeleton-content {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.skeleton-avatar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
}

.skeleton-button {
  height: 40px;
  border-radius: var(--radius-sm);
  max-width: 160px;
}

.skeleton-table {
  width: 100%;
}

.skeleton-row {
  display: flex;
  gap: 16px;
}

.skeleton-cell {
  flex: 1;
  height: 16px;
  border-radius: var(--radius-sm);
}
</style>