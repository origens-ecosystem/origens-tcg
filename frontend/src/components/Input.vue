<script setup lang="ts">
import { computed, ref } from 'vue'

interface Props {
  modelValue?: string | number
  type?: 'text' | 'email' | 'password' | 'number' | 'tel' | 'url' | 'search'
  placeholder?: string
  disabled?: boolean
  readonly?: boolean
  required?: boolean
  error?: string
  hint?: string
  autocomplete?: string
  min?: number | string
  max?: number | string
  step?: number | string
  minlength?: number
  maxlength?: number
  pattern?: string
  placeholder?: string
}

const props = withDefaults(defineProps<Props>(), {
  type: 'text',
  disabled: false,
  readonly: false,
  required: false
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string | number): void
  (e: 'blur'): void
  (e: 'focus'): void
  (e: 'input'): void
}>()

const inputRef = ref<HTMLInputElement | null>(null)
const focused = ref(false)

const classes = computed(() => [
  'form-input',
  { 'form-input-error': props.error, 'form-input-disabled': props.disabled, 'form-input-focused': focused.value }
])

function handleInput(e: Event) {
  const target = e.target as HTMLInputElement
  $emit('update:modelValue', target.value)
  $emit('input')
}

function handleBlur(e: FocusEvent) {
  focused.value = false
  $emit('blur')
}

function handleFocus(e: FocusEvent) {
  focused.value = true
  $emit('focus')
}

function handleChange(e: Event) {
  const target = e.target as HTMLInputElement
  $emit('update:modelValue', target.value)
}
</script>

<template>
  <input
    ref="inputRef"
    :type="type"
    :value="modelValue"
    :placeholder="placeholder"
    :disabled="disabled"
    :readonly="readonly"
    :required="required"
    :autocomplete="autocomplete"
    :min="min"
    :max="max"
    :step="step"
    :minlength="minlength"
    :maxlength="maxlength"
    :pattern="pattern"
    :aria-invalid="!!error"
    :aria-describedby="error ? `${inputId}-error` : hint ? `${inputId}-hint` : undefined"
    :class="classes"
    @input="handleInput"
    @blur="handleBlur"
    @focus="handleFocus"
    @change="handleChange"
  />
  <span v-if="error" id="`${inputId}-error`" class="form-error">{{ error }}</span>
  <span v-else-if="hint" id="`${inputId}-hint`" class="form-hint">{{ hint }}</span>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'

interface Props {
  modelValue?: string | number
  type?: 'text' | 'email' | 'password' | 'number' | 'tel' | 'url' | 'search'
  placeholder?: string
  disabled?: boolean
  readonly?: boolean
  required?: boolean
  error?: string
  hint?: string
  autocomplete?: string
  min?: number | string
  max?: number | string
  step?: number | string
  minlength?: number
  maxlength?: number
  pattern?: string
  placeholder?: string
}

const props = withDefaults(defineProps<Props>(), {
  type: 'text',
  disabled: false,
  readonly: false,
  required: false
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string | number): void
  (e: 'blur'): void
  (e: 'focus'): void
  (e: 'input'): void
}>()

const inputRef = ref<HTMLInputElement | null>(null)
const focused = ref(false)

const classes = computed(() => [
  'form-input',
  { 'form-input-error': props.error, 'form-input-disabled': props.disabled, 'form-input-focused': focused.value }
])

function handleInput(e: Event) {
  const target = e.target as HTMLInputElement
  $emit('update:modelValue', target.value)
  $emit('input')
}

function handleBlur(e: FocusEvent) {
  focused.value = false
  $emit('blur')
}

function handleFocus(e: FocusEvent) {
  focused.value = true
  $emit('focus')
}

function handleChange(e: Event) {
  const target = e.target as HTMLInputElement
  $emit('update:modelValue', target.value)
}
</script>

<style scoped>
.form-input {
  width: 100%;
  padding: 10px 14px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text);
  font: inherit;
  font-size: 13px;
  transition: var(--transition);
}

.form-input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}

.form-input::placeholder {
  color: var(--text-dim);
}

.form-input:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  background: var(--surface2);
}

.form-input-error {
  border-color: #c03028;
}

.form-input-error:focus {
  border-color: #c03028;
  box-shadow: 0 0 0 3px rgba(192, 48, 40, 0.2);
}

.form-input-focused {
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}
</style>