<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  src?: string
  alt?: string
  name?: string
  size?: 'sm' | 'md' | 'lg' | 'xl'
  shape?: 'circle' | 'square'
  status?: 'online' | 'offline' | 'busy' | 'away'
  fallbackColor?: string
}

const props = withDefaults(defineProps<Props>(), {
  size: 'md',
  shape: 'circle'
})

const sizeClasses = computed(() => ({
  'avatar-sm': props.size === 'sm',
  'avatar-md': props.size === 'md',
  'avatar-lg': props.size === 'lg',
  'avatar-xl': props.size === 'xl'
})

const initials = computed(() => {
  if (!props.name) return '?'
  return props.name
    .split(' ')
    .map(n => n[0])
    .slice(0, 2)
    .join('')
    .toUpperCase()
})

const bgColor = computed(() => {
  if (props.fallbackColor) return props.fallbackColor
  const colors = [
    '#f08030', '#6890f0', '#78c850', '#f8d030',
    '#f85888', '#98d8d8', '#7038f8', '#705848',
    '#ee99ac', '#a8a878', '#c03028', '#a040a0',
    '#e0c068', '#a890f0', '#a8b820', '#b8a038',
    '#705898', '#7038f8', '#b8b8d0', '#ee99ac'
  ]
  let hash = 0
  for (let i = 0; i < (props.name || 'User').length; i++) {
    hash = (hash * 31 + (props.name || 'User').charCodeAt(i)) >>> 0
  }
  return colors[hash % colors.length]
})
</script>

<template>
  <div class="avatar" :class="[sizeClasses, { 'avatar-online': status === 'online', 'avatar-offline': status === 'offline', 'avatar-busy': status === 'busy', 'avatar-away': status === 'away' }]" :style="{ backgroundColor: src ? 'transparent' : bgColor }">
    <img v-if="src" :src="src" :alt="alt || name" class="avatar-image" loading="lazy" />
    <span v-else class="avatar-initials" :style="{ backgroundColor: bgColor }">{{ initials }}</span>
    <span v-if="status" class="avatar-status" :class="status"></span>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  src?: string
  alt?: string
  name?: string
  size?: 'sm' | 'md' | 'lg' | 'xl'
  shape?: 'circle' | 'square'
  status?: 'online' | 'offline' | 'busy' | 'away'
  fallbackColor?: string
}

const props = withDefaults(defineProps<Props>(), {
  size: 'md',
  shape: 'circle'
})

const sizeClasses = computed(() => ({
  'avatar-sm': props.size === 'sm',
  'avatar-md': props.size === 'md',
  'avatar-lg': props.size === 'lg',
  'avatar-xl': props.size === 'xl'
})

const initials = computed(() => {
  if (!props.name) return '?'
  return props.name
    .split(' ')
    .map(n => n[0])
    .slice(0, 2)
    .join('')
    .toUpperCase()
})

const bgColor = computed(() => {
  if (props.fallbackColor) return props.fallbackColor
  const colors = [
    '#f08030', '#6890f0', '#78c850', '#f8d030',
    '#f85888', '#98d8d8', '#7038f8', '#705848',
    '#ee99ac', '#a8a878', '#c03028', '#a040a0',
    '#e0c068', '#a890f0', '#a8b820', '#b8a038',
    '#705898', '#7038f8', '#b8b8d0', '#ee99ac'
  ]
  let hash = 0
  for (let i = 0; i < (props.name || 'User').length; i++) {
    hash = (hash * 31 + (props.name || 'User').charCodeAt(i)) >>> 0
  }
  return colors[hash % colors.length]
})
</script>

<style scoped>
.avatar {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  flex-shrink: 0;
}

.avatar-sm { width: 28px; height: 28px; font-size: 10px; }
.avatar-md { width: 40px; height: 40px; font-size: 14px; }
.avatar-lg { width: 56px; height: 56px; font-size: 18px; }
.avatar-xl { width: 80px; height: 80px; font-size: 24px; }

.avatar-square { border-radius: var(--radius-sm); }
.avatar-circle { border-radius: 50%; }

.avatar-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-initials {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 100%;
  font-weight: 700;
  color: white;
  text-transform: uppercase;
  font-size: inherit;
}

.avatar-status {
  position: absolute;
  bottom: 0;
  right: 0;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  border: 2px solid var(--bg);
  box-shadow: 0 0 0 2px var(--bg);
}

.avatar-status.online { background: var(--grass); }
.avatar-status.offline { background: var(--text-muted); }
.avatar-status.busy { background: #c03028; }
.avatar-status.away { background: #e8bd68; }
</style>