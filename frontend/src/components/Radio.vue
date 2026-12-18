<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  modelValue: string
  options: Array<{ value: string; label: string; disabled?: boolean }>
  disabled?: boolean
  direction?: 'horizontal' | 'vertical'
  label?: string
}

const props = withDefaults(defineProps<Props>(), {
  disabled: false,
  direction: 'vertical'
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
  (e: 'change', value: string): void
}>()

const classes = computed(() => [
  'radio-group',
  { 'radio-group-horizontal': props.direction === 'horizontal' }
])

function select(option: { value: string; label: string; disabled?: boolean }) {
  if (option.disabled || props.disabled) return
  $emit('update:modelValue', option.value)
  $emit('change', option.value)
}
</script>

<template>
  <fieldset :class="classes" :disabled="disabled">
    <legend v-if="label" class="radio-group-label">{{ label }}</legend>
    <div class="radio-options" :class="{ 'radio-horizontal': direction === 'horizontal' }">
      <label v-for="option in options" :key="option.value" class="radio-option" :class="{ disabled: option.disabled || disabled }">
        <input
          type="radio"
          :value="option.value"
          :checked="modelValue === option.value"
          :disabled="disabled || option.disabled"
          @change="$emit('update:modelValue', option.value); $emit('change', option.value)"
        >
        <span class="radio-label">{{ option.label }}</span>
      </label>
    </div>
  </fieldset>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  modelValue: string
  options: Array<{ value: string; label: string; disabled?: boolean }>
  disabled?: boolean
  direction?: 'horizontal' | 'vertical'
  label?: string
}

const props = withDefaults(defineProps<Props>(), {
  disabled: false,
  direction: 'vertical'
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
  (e: 'change', value: string): void
}>()

const classes = computed(() => [
  'radio-group',
  { 'radio-group-horizontal': props.direction === 'horizontal' }
])

function select(option: { value: string; label: string; disabled?: boolean }) {
  if (option.disabled || props.disabled) return
  $emit('update:modelValue', option.value)
  $emit('change', option.value)
}
</script>

<style scoped>
.radio-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.radio-group-horizontal {
  flex-direction: row;
  flex-wrap: wrap;
  gap: 16px;
}

.radio-option {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  background: var(--surface);
  transition: var(--transition);
}

.radio-option:hover:not(.disabled) {
  border-color: var(--accent);
  background: var(--surface-hover);
}

.radio-group-horizontal .radio-option {
  min-width: 140px;
}

.radio-option.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.radio-input {
  position: absolute;
  opacity: 0;
  width: 0;
  height: 0;
}

.radio-dot {
  width: 20px;
  height: 20px;
  border: 2px solid var(--border);
  border-radius: 50%;
  background: var(--surface);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: var(--transition);
  flex-shrink: 0;
}

.radio-checked .radio-dot {
  border-color: var(--accent);
  background: var(--accent);
}

.radio-checked .radio-dot::after {
  content: '';
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--black);
}

.radio-label {
  font-size: 13px;
  color: var(--text);
  cursor: pointer;
}
</style>