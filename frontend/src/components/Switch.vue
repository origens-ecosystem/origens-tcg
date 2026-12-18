<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  modelValue: boolean
  disabled?: boolean
  size?: 'sm' | 'md' | 'lg'
  label?: string
}

const props = withDefaults(defineProps<Props>(), {
  modelValue: false,
  disabled: false,
  size: 'md'
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: boolean): void
  (e: 'change', value: boolean): void
}>()

const classes = computed(() => [
  'switch',
  `switch-${props.size}`,
  { 'switch-checked': props.modelValue, 'switch-disabled': props.disabled }
])

function toggle() {
  if (props.disabled) return
  $emit('update:modelValue', !props.modelValue)
  $emit('change', !props.modelValue)
}
</script>

<template>
  <label class="switch" :class="classes" @click="toggle">
    <input type="checkbox" :checked="modelValue" :disabled="disabled" class="switch-input" @change="$emit('update:modelValue', $event.target.checked)">
    <span class="switch-slider"></span>
  </label>
  <label v-if="label" class="switch-label">{{ label }}</label>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  modelValue: boolean
  disabled?: boolean
  size?: 'sm' | 'md' | 'lg'
  label?: string
}

const props = withDefaults(defineProps<Props>(), {
  modelValue: false,
  disabled: false,
  size: 'md'
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: boolean): void
  (e: 'change', value: boolean): void
}>()

const classes = computed(() => [
  'switch',
  `switch-${props.size}`,
  { 'switch-checked': props.modelValue, 'switch-disabled': props.disabled }
])

function toggle() {
  if (props.disabled) return
  $emit('update:modelValue', !props.modelValue)
  $emit('change', !props.modelValue)
}
</script>

<style scoped>
.switch {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  user-select: none;
}

.switch-disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.switch-input {
  position: absolute;
  opacity: 0;
  width: 0;
  height: 0;
}

.switch-slider {
  position: relative;
  display: inline-block;
  width: 44px;
  height: 24px;
  background: var(--border);
  border-radius: 100px;
  transition: var(--transition);
  box-shadow: inset 0 1px 3px rgba(0,0,0,0.3);
}

.switch-sm .switch-slider { width: 32px; height: 18px; }
.switch-lg .switch-slider { width: 56px; height: 30px; }

.switch-checked .switch-slider {
  background: var(--accent);
  box-shadow: inset 0 1px 3px rgba(0,0,0,0.2), 0 0 0 2px var(--accent-glow);
}

.switch-slider::before {
  content: '';
  position: absolute;
  top: 2px;
  left: 2px;
  width: 20px;
  height: 20px;
  background: white;
  border-radius: 50%;
  transition: var(--transition);
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}

.switch-sm .switch-slider::before { width: 14px; height: 14px; }
.switch-lg .switch-slider::before { width: 26px; height: 26px; }

.switch-checked .switch-slider::before {
  transform: translateX(22px);
}

.switch-sm .switch-checked .switch-slider::before { transform: translateX(14px); }
.switch-lg .switch-checked .switch-slider::before { transform: translateX(28px); }

.switch:focus-within .switch-slider {
  box-shadow: 0 0 0 3px var(--accent-glow);
}
</style>