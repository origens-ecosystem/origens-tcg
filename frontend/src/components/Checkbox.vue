<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  modelValue: boolean
  disabled?: boolean
  indeterminate?: boolean
  label?: string
  value?: string
}

const props = withDefaults(defineProps<Props>(), {
  modelValue: false,
  disabled: false,
  indeterminate: false
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: boolean): void
  (e: 'change', value: boolean): void
}>()

const classes = computed(() => [
  'checkbox',
  { 'checkbox-checked': props.modelValue, 'checkbox-indeterminate': props.indeterminate, 'checkbox-disabled': props.disabled }
])

function toggle() {
  if (props.disabled) return
  $emit('update:modelValue', !props.modelValue)
  $emit('change', !props.modelValue)
}
</script>

<template>
  <label class="checkbox" :class="classes" @click="toggle">
    <input type="checkbox" :checked="modelValue" :indeterminate="indeterminate" :disabled="disabled" class="checkbox-input" @change="$emit('update:modelValue', $event.target.checked)">
    <span class="checkbox-box">
      <svg v-if="modelValue && !indeterminate" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>
      <svg v-else-if="indeterminate" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="5" y1="12" x2="19" y2="12"/></svg>
    </span>
    <span v-if="label" class="checkbox-label">{{ label }}</span>
  </label>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  modelValue: boolean
  disabled?: boolean
  indeterminate?: boolean
  label?: string
  value?: string
}

const props = withDefaults(defineProps<Props>(), {
  modelValue: false,
  disabled: false,
  indeterminate: false
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: boolean): void
  (e: 'change', value: boolean): void
}>()

const classes = computed(() => [
  'checkbox',
  { 'checkbox-checked': props.modelValue, 'checkbox-indeterminate': props.indeterminate, 'checkbox-disabled': props.disabled }
])

function toggle() {
  if (props.disabled) return
  $emit('update:modelValue', !props.modelValue)
  $emit('change', !props.modelValue)
}
</script>

<style scoped>
.checkbox {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  user-select: none;
}

.checkbox-disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.checkbox-input {
  position: absolute;
  opacity: 0;
  width: 0;
  height: 0;
}

.checkbox-box {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 20px;
  height: 20px;
  border: 2px solid var(--border);
  border-radius: 4px;
  background: var(--surface);
  transition: var(--transition);
  flex-shrink: 0;
}

.checkbox:hover:not(.checkbox-disabled) .checkbox-box {
  border-color: var(--accent);
}

.checkbox-checked .checkbox-box {
  background: var(--accent);
  border-color: var(--accent);
}

.checkbox-indeterminate .checkbox-box {
  background: var(--accent);
  border-color: var(--accent);
}

.checkbox-box svg {
  width: 14px;
  height: 14px;
  color: var(--black);
  stroke-width: 3;
  stroke-linecap: round;
  stroke-linejoin: round;
}

.checkbox-label {
  font-size: 13px;
  color: var(--text);
  user-select: none;
}
</style>