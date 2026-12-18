<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  label?: string
  error?: string
  hint?: string
  required?: boolean
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  required: false,
  disabled: false
})

const inputId = computed(() => `field-${Math.random().toString(36).substr(2, 9)}`)
</script>

<template>
  <div class="form-field" :class="{ 'form-field-error': error, 'form-field-disabled': disabled }">
    <label v-if="label" :for="inputId" class="form-label">
      {{ label }}
      <span v-if="required" class="form-required" aria-hidden="true">*</span>
    </label>
    <slot />
    <p v-if="error" class="form-error" role="alert">{{ error }}</p>
    <p v-else-if="hint" class="form-hint">{{ hint }}</p>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  label?: string
  error?: string
  hint?: string
  required?: boolean
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  required: false,
  disabled: false
})

const inputId = computed(() => `field-${Math.random().toString(36).substr(2, 9)}`)
</script>

<style scoped>
.form-field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  font-weight: 600;
  color: var(--text);
}

.form-required {
  color: #c03028;
}

.form-field-disabled {
  opacity: 0.6;
}

.form-error {
  font-size: 12px;
  color: #c03028;
  margin: 0;
  display: flex;
  align-items: center;
  gap: 4px;
}

.form-error::before {
  content: '';
  width: 10px;
  height: 10px;
  background: #c03028;
  border-radius: 50%;
  flex-shrink: 0;
}

.form-hint {
  font-size: 11px;
  color: var(--text-muted);
  margin: 0;
}
</style>