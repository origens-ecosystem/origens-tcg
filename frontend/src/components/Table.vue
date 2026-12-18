<script setup lang="ts">
import { computed, ref } from 'vue'

interface Props {
  columns: Array<{ key: string; label: string; sortable?: boolean; width?: string; render?: (row: any) => any }>
  data: Array<Record<string, any>>
  keyField: string
  selectable?: boolean
  selected?: string[]
  striped?: boolean
  hoverable?: boolean
  emptyText?: string
  loading?: boolean
}

interface Props {
  columns: Array<{ key: string; label: string; sortable?: boolean; width?: string; render?: (row: any) => any }>
  data: Array<Record<string, any>>
  keyField: string
  selectable?: boolean
  selected?: string[]
  striped?: boolean
  hoverable?: boolean
  emptyText?: string
  loading?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  selectable: false,
  selected: () => [],
  striped: true,
  hoverable: true,
  emptyText: 'Cap dades disponibles',
  loading: false
})

const emit = defineEmits<{
  (e: 'update:selected', value: string[]): void
  (e: 'row-click', row: Record<string, any>): void
  (e: 'sort', key: string, order: 'asc' | 'desc'): void
}>()

const sortKey = ref('')
const sortOrder = ref<'asc' | 'desc'>('asc')
const localSelected = ref<string[]>(props.selected || [])

const sortedData = computed(() => {
  if (!props.sortable) return props.data
  return [...props.data].sort((a, b) => {
    const aVal = a[sortKey.value]
    const bVal = b[sortKey.value]
    if (aVal < bVal) return sortOrder.value === 'asc' ? -1 : 1
    if (aVal > bVal) return sortOrder.value === 'asc' ? 1 : -1
    return 0
  })
}

const isSelected = (id: string) => props.selected.includes(id)
const isAllSelected = computed(() => props.data.length > 0 && props.data.every(row => props.selected.includes(row[props.keyField])))
const isIndeterminate = computed(() => props.selected.length > 0 && !isAllSelected.value)

function handleSelectAll() {
  if (isAllSelected.value) {
    emit('update:selected', [])
  } else {
    emit('update:selected', props.data.map(row => row[props.keyField]))
  }
}

function toggleRow(id: string) {
  const selected = props.selected.includes(id)
  emit('update:selected', selected
    ? props.selected.filter(id => id !== id)
    : [...props.selected, id]
  )
}

function handleSort(key: string) {
  if (sortKey.value === key) {
    sortOrder.value = sortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    sortKey.value = key
    sortOrder.value = 'asc'
  }
  emit('sort', sortKey.value, sortOrder.value)
}

function handleRowClick(row: Record<string, any>) {
  emit('row-click', row)
}
</script>

<template>
  <div class="table-container" :class="{ 'table-loading': loading }">
    <div class="table-wrapper">
      <table class="table" :class="{ 'table-striped': striped, 'table-hoverable': hoverable }">
        <thead>
          <tr>
            <th v-if="selectable" class="col-select" style="width: 48px;">
              <input type="checkbox" :checked="isAllSelected" :indeterminate="isIndeterminate" @change="handleSelectAll" aria-label="Seleccionar tots">
            </th>
            <th v-for="col in columns" :key="col.key" :class="{ sortable: col.sortable }" :style="{ width: col.width }" scope="col">
              <div class="th-content">
                <span>{{ col.label }}</span>
                <button v-if="col.sortable" class="sort-btn" @click="handleSort(col.key)" aria-label="Ordenar per {{ col.label }}">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <polyline :points="sortKey === col.key && sortOrder === 'asc' ? '18 15 12 9 6 15' : sortKey === col.key && sortOrder === 'desc' ? '6 9 12 15 18 9' : '18 15 12 9 6 15'"/>
                  </svg>
                </button>
              </div>
            </th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in data" :key="row[keyField]" :class="{ 'table-row-selected': selected.includes(row[keyField]) }" @click="$emit('row-click', row)">
            <td v-if="selectable" class="col-select">
              <input type="checkbox" :checked="selected.includes(row[keyField])" @change="toggleRow(row[keyField])" :value="row[keyField]">
            </td>
            <td v-for="col in columns" :key="col.key">
              <component v-if="col.render" :is="col.render" :row="row" :value="row[col.key]" />
              <span v-else>{{ row[col.key] }}</span>
            </td>
          </tr>
          <tr v-if="data.length === 0">
            <td :colspan="columns.length + (selectable ? 1 : 0)" class="empty-row">
              <div class="table-empty">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="6" y1="8" x2="18" y2="8"/><line x1="6" y1="12" x2="18" y2="12"/><line x1="6" y1="16" x2="18" y2="16"/></svg>
                <span>{{ emptyText }}</span>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    <div v-if="loading" class="table-loading-overlay">
      <div class="spinner"></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

interface Props {
  columns: Array<{ key: string; label: string; sortable?: boolean; width?: string; render?: (row: any) => any }>
  data: Array<Record<string, any>>
  keyField: string
  selectable?: boolean
  selected?: string[]
  striped?: boolean
  hoverable?: boolean
  emptyText?: string
  loading?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  selectable: false,
  selected: () => [],
  striped: true,
  hoverable: true,
  emptyText: 'Cap dades disponibles',
  loading: false
})

const emit = defineEmits<{
  (e: 'update:selected', value: string[]): void
  (e: 'row-click', row: Record<string, any>): void
  (e: 'sort', key: string, order: 'asc' | 'desc'): void
}>()

const sortKey = ref('')
const sortOrder = ref<'asc' | 'desc'>('asc')

const isAllSelected = computed(() => props.data.length > 0 && props.data.every(row => props.selected.includes(row[props.keyField])))
const isIndeterminate = computed(() => props.selected.length > 0 && props.data.some(row => !props.selected.includes(row[props.keyField])))

function handleSelectAll() {
  if (props.data.every(row => props.selected.includes(row[props.keyField]))) {
    emit('update:selected', [])
  } else {
    emit('update:selected', props.data.map(row => row[props.keyField]))
  }
}

function toggleRow(id: string) {
  const selected = props.selected.includes(id)
  emit('update:selected', props.selected.includes(id)
    ? props.selected.filter(id => id !== id)
    : [...props.selected, id])
}

function handleSort(key: string) {
  if (sortKey.value === key) {
    sortOrder.value = sortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    sortKey.value = key
    sortOrder.value = 'asc'
  }
  emit('sort', sortKey.value, sortOrder.value)
}
</script>

<style scoped>
.table-container {
  overflow-x: auto;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  background: var(--surface);
}

.table-wrapper {
  overflow-x: auto;
}

.table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

.table th,
.table td {
  padding: 12px 16px;
  text-align: left;
  border-bottom: 1px solid var(--border);
}

.table th {
  background: var(--bg-elevated);
  font-weight: 600;
  color: var(--text);
  white-space: nowrap;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: var(--text-muted);
}

.table th:first-child,
.table td:first-child {
  padding-left: 16px;
}

.table th:last-child,
.table td:last-child {
  padding-right: 16px;
}

.table td {
  color: var(--text);
}

.table-striped tbody tr:nth-child(even) {
  background: var(--surface2);
}

.table-hoverable tbody tr:hover {
  background: var(--surface-hover);
}

.table-row-selected {
  background: rgba(255, 203, 5, 0.1) !important;
}

.table td:first-child,
.table th:first-child {
  padding-left: 16px;
}

.table td:last-child,
.table th:last-child {
  padding-right: 16px;
}

.col-select {
  width: 48px;
  text-align: center;
}

.th-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.sort-btn {
  background: transparent;
  border: none;
  padding: 4px;
  cursor: pointer;
  color: var(--text-muted);
  border-radius: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.sort-btn:hover {
  color: var(--accent);
  background: var(--surface-hover);
}

.table-empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  padding: 40px 20px;
  color: var(--text-muted);
  text-align: center;
}

.table-empty svg {
  width: 48px;
  height: 48px;
  opacity: 0.5;
}

.table-empty span {
  font-size: 13px;
  color: var(--text-muted);
}

.table-loading {
  position: relative;
}

.table-loading-overlay {
  position: absolute;
  inset: 0;
  background: rgba(var(--bg), 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 10;
}

.spinner {
  width: 32px;
  height: 32px;
  border: 3px solid var(--border);
  border-top-color: var(--accent);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
</style>