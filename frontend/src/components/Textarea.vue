<script setup lang="ts">
import { computed, ref } from 'vue'

interface Props {
  modelValue?: string
  placeholder?: string
  disabled?: boolean
  readonly?: boolean
  required?: boolean
  error?: string
  hint?: string
  rows?: number
  minlength?: number
  maxlength?: number
  placeholder?: string
}

const props = withDefaults(defineProps<Props>(), {
  disabled: false,
  readonly: false,
  required: false,
  rows: 4
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
  (e: 'blur'): void
  (e: 'focus'): void
  (e: 'input'): void
}>()

const textareaRef = ref<HTMLTextAreaElement | null>(null)
const focused = ref(false)

const classes = computed(() => [
  'form-textarea',
  { 'form-textarea-error': props.error, 'form-textarea-disabled': props.disabled, 'form-textarea-focused': focused.value }
])

function handleInput(e: Event) {
  const target = e.target as HTMLTextAreaElement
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
  const target = e.target as HTMLTextAreaElement
  $emit('update:modelValue', target.value)
}
</script>

<template>
  <textarea
    ref="textareaRef"
    :value="modelValue"
    :placeholder="placeholder"
    :disabled="disabled"
    :readonly="readonly"
    :required="required"
    :rows="rows"
    :minlength="minlength"
    :maxlength="maxlength"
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
  modelValue?: string
  placeholder?: string
  disabled?: boolean
  readonly?: boolean
  required?: boolean
  error?: string
  hint?: string
  rows?: number
  minlength?: number
  maxlength?: number
  placeholder?: string
}

const props = withDefaults(defineProps<Props>(), {
  disabled: false,
  readonly: false,
  required: false,
  rows: 4
})

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
  (e: 'blur'): void
  (e: 'focus'): void
  (e: 'input'): void
}>()

const textareaRef = ref<HTMLTextAreaElement | null>(null)
const focused = ref(false)

const inputId = `textarea-${Math.random().toString(36).substr(2, 9)}`

const classes = computed(() => [
  'form-textarea',
  { 'form-textarea-error': props.error, 'form-textarea-disabled': props.disabled, 'form-textarea-focused': focused.value }
])

function handleInput(e: Event) {
  const target = e.target as HTMLTextAreaElement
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
  const target = e.target as HTMLTextAreaElement
  $emit('update:modelValue', target.value)
}
</script>

<style scoped>
.form-textarea {
  width: 100%;
  padding: 10px 14px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  color: var(--text);
  font: inherit;
  font-size: 13px;
  line-height: 1.5;
  resize: vertical;
  min-height: 100px;
  transition: var(--transition);
}

.form-textarea:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}

.form-textarea::placeholder {
  color: var(--text-dim);
}

.form-textarea:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  background: var(--surface2);
}

.form-textarea-error {
  border-color: #c03028;
}

.form-textarea-error:focus {
  border-color: #c03028;
  box-shadow: 0 0 0 3px rgba(192, 48, 40, 0.2);
}

.form-textarea-focused {
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-glow);
}
</style>