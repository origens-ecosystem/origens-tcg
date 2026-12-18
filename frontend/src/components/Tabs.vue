<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  tabs: Array<{ id: string; label: string; disabled?: boolean }>
  value?: string
  variant?: 'line' | 'pills' | 'cards'
}

const props = withDefaults(defineProps<Props>(), {
  value: ''
})

const emit = defineEmits<{
  (e: 'update:value', value: string): void
}>()

const activeTab = computed({
  get() {
    return props.value || props.tabs[0]?.id || ''
  },
  set(val) {
    $emit('update:value', val)
  }
})

function selectTab(tabId: string) {
  if (props.tabs.find(t => t.id === tabId)?.disabled) return
  $emit('update:value', tabId)
}
</script>

<template>
  <div class="tabs" :class="`tabs--${variant}`">
    <div class="tabs-nav" role="tablist" aria-label="Pestanyes">
      <button
        v-for="tab in tabs"
        :key="tab.id"
        :id="`tab-${tab.id}`"
        role="tab"
        :aria-selected="activeTab === tab.id"
        :aria-controls="`panel-${tab.id}`"
        :aria-disabled="tab.disabled"
        :class="['tab', { active: activeTab === tab.id, disabled: tab.disabled }]"
        @click="tab.disabled || selectTab(tab.id)"
        :aria-selected="activeTab === tab.id"
      >
        {{ tab.label }}
      </button>
    </div>

    <div class="tabs-indicator" v-if="variant === 'line'" :style="indicatorStyle"></div>

    <div class="tabs-panels">
      <div
        v-for="tab in tabs"
        :key="tab.id"
        :id="`panel-${tab.id}`"
        role="tabpanel"
        :aria-labelledby="`tab-${tab.id}`"
        :hidden="activeTab !== tab.id"
        class="tabs-panel"
      >
        <slot :name="tab.id" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted, watch } from 'vue'

interface Props {
  tabs: Array<{ id: string; label: string; disabled?: boolean }>
  value?: string
  variant?: 'line' | 'pills' | 'cards'
}

const props = withDefaults(defineProps<Props>(), {
  value: '',
  variant: 'line'
})

const emit = defineEmits<{
  (e: 'update:value', value: string): void
}>()

const activeTab = ref(props.value || props.tabs[0]?.id || '')
const indicatorRef = ref<HTMLElement | null>(null)

const activeTabEl = computed(() => {
  return document.getElementById(`tab-${activeTab.value}`)
})

const indicatorStyle = computed(() => {
  const el = document.getElementById(`tab-${activeTab.value}`)
  if (!el) return {}
  return {
    width: `${el.offsetWidth}px`,
    left: `${el.offsetLeft}px`
  })
}

watch(() => props.value, (val) => {
  if (val && !props.tabs.some(t => t.id === val)) {
    console.warn(`Tab ${val} not found`)
  }
})
</script>

<template>
  <div class="tabs" :class="`tabs--${variant}`">
    <div class="tabs-nav" role="tablist" aria-label="Pestanyes">
      <button
        v-for="tab in tabs"
        :key="tab.id"
        :id="`tab-${tab.id}`"
        role="tab"
        :aria-selected="activeTab === tab.id"
        :aria-controls="`panel-${tab.id}`"
        :aria-disabled="tab.disabled"
        :class="['tab', { active: activeTab === tab.id, disabled: tab.disabled }]"
        @click="tab.disabled || (activeTab = tab.id)"
      >
        {{ tab.label }}
      </button>
    </div>

    <div v-if="variant === 'line'" class="tabs-indicator" ref="indicatorRef" :style="indicatorStyle"></div>

    <div class="tabs-panels">
      <div
        v-for="tab in tabs"
        :key="tab.id"
        :id="`panel-${tab.id}`"
        role="tabpanel"
        :aria-labelledby="`tab-${tab.id}`"
        :hidden="activeTab !== tab.id"
        class="tabs-panel"
      >
        <slot :name="tab.id" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted, watch } from 'vue'

interface Props {
  tabs: Array<{ id: string; label: string; disabled?: boolean }>
  value?: string
  variant?: 'line' | 'pills' | 'cards'
}

const props = withDefaults(defineProps<Props>(), {
  value: '',
  variant: 'line'
})

const emit = defineEmits<{
  (e: 'update:value', value: string): void
}>()

const activeTab = ref(props.value || props.tabs[0]?.id || '')
const indicatorRef = ref<HTMLElement | null>(null)

const indicatorStyle = computed(() => {
  const el = document.getElementById(`tab-${activeTab.value}`)
  if (!el) return {}
  return {
    width: `${el.offsetWidth}px`,
    left: `${el.offsetLeft}px`
  })
}

watch(() => props.value, (val) => {
  if (val && !props.tabs.some(t => t.id === val)) {
    console.warn(`Tab ${val} not found`)
  }
})
</script>

<style scoped>
.tabs {
  display: flex;
  flex-direction: column;
}

.tabs-nav {
  display: flex;
  gap: 4px;
  border-bottom: 1px solid var(--border);
  padding-bottom: 4px;
  margin-bottom: 16px;
}

.tab {
  padding: 10px 16px;
  border: none;
  background: transparent;
  color: var(--text-muted);
  font: inherit;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition: var(--transition);
  white-space: nowrap;
}

.tab:hover:not(:disabled) {
  color: var(--text);
  background: var(--surface-hover);
}

.tab.active {
  color: var(--accent);
}

.tab:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.tabs-indicator {
  position: absolute;
  bottom: -1px;
  height: 2px;
  background: var(--accent);
  border-radius: 1px;
  transition: left 0.2s ease, width 0.2s ease;
}

.tabs-panels {
  animation: fadeIn 0.2s ease;
}

.tabs-panel {
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(4px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>