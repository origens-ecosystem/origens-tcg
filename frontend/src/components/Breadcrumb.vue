<script setup lang="ts">
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const router = useRouter()
const route = useRoute()

const props = defineProps<{
  items?: Array<{ label: string; to?: string; icon?: string }>
  separator?: string
  homeLabel?: string
}()

const emit = defineEmits<{
  (e: 'navigate', path: string): void
}>()

const breadcrumbs = computed(() => {
  if (props.items && props.items.length > 0) {
    return props.items
  }

  // Auto-generate from route
  const segments = route.path.split('/').filter(Boolean)
  return segments.map((segment, index) => {
    const path = '/' + segments.slice(0, index + 1).join('/')
    return {
      label: segment.charAt(0).toUpperCase() + segment.slice(1).replace(/-/g, ' '),
      to: path
    }
  })
}

function navigate(to: string) {
  router.push(to)
}
</script>

<template>
  <nav class="breadcrumb" aria-label="Fil d'Ariane" v-if="breadcrumbs.length > 0">
    <ol class="breadcrumb-list">
      <li class="breadcrumb-item">
        <router-link :to="/" class="breadcrumb-link">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>
            <polyline points="9 22 9 12 15 12 15 22"/>
          </svg>
        </router-link>
      </li>
      <li v-for="(item, index) in breadcrumbs" :key="item.to || index" class="breadcrumb-item">
        <span v-if="index < breadcrumbs.length - 1" class="breadcrumb-separator" aria-hidden="true">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="9 18 15 12 9 6"/>
          </svg>
        </span>
        <router-link v-if="item.to" :to="item.to" class="breadcrumb-link">{{ item.label }}</router-link>
        <span v-else class="breadcrumb-current" aria-current="page">{{ item.label }}</span>
      </li>
    </ol>
  </nav>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const router = useRouter()
const route = useRoute()

interface Props {
  items?: Array<{ label: string; to?: string; icon?: string }>
  separator?: string
  homeLabel?: string
}

const props = withDefaults(defineProps<Props>(), {
  separator: '/',
  homeLabel: 'Inici'
})

const emit = defineEmits<{
  (e: 'navigate', path: string): void
}>()

const breadcrumbs = computed(() => {
  if (props.items && props.items.length > 0) {
    return props.items
  }

  const segments = route.path.split('/').filter(Boolean)
  return segments.map((segment, index) => {
    const path = '/' + segments.slice(0, index + 1).join('/')
    return {
      label: segment.charAt(0).toUpperCase() + segment.slice(1).replace(/-/g, ' '),
      to: path
    }
  })
}

function navigate(to: string) {
  router.push(to)
}
</script>

<style scoped>
.breadcrumb {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 4px;
  font-size: 13px;
  color: var(--text-muted);
}

.breadcrumb-list {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 4px;
  list-style: none;
  margin: 0;
  padding: 0;
}

.breadcrumb-item {
  display: flex;
  align-items: center;
  gap: 4px;
}

.breadcrumb-separator {
  color: var(--text-dim);
  flex-shrink: 0;
}

.breadcrumb-link {
  color: var(--text-muted);
  text-decoration: none;
  font-size: 13px;
  transition: var(--transition);
}

.breadcrumb-link:hover {
  color: var(--accent);
}

.breadcrumb-current {
  color: var(--text);
  font-weight: 500;
  font-size: 13px;
}

.breadcrumb-link svg,
.breadcrumb-separator svg {
  width: 14px;
  height: 14px;
  flex-shrink: 0;
}
</style>