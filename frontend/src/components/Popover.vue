<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

interface Props {
  content: string
  placement?: 'top' | 'bottom' | 'left' | 'right'
  trigger?: 'hover' | 'click' | 'focus'
  disabled?: boolean
  offset?: number
}

const props = withDefaults(defineProps<Props>(), {
  placement: 'top',
  disabled: false
})

const visible = ref(false)
const popoverRef = ref<HTMLElement | null>(null)
const triggerRef = ref<HTMLElement | null>(null)
let showTimeout: number | null = null
let hideTimeout: number | null = null

const show = () => {
  if (props.disabled) return
  clearTimeout(hideTimeout)
  showTimeout = window.setTimeout(() => {
    visible.value = true
  }, 100)
}

const hide = () => {
  clearTimeout(showTimeout)
  hideTimeout = window.setTimeout(() => {
    visible.value = false
  }, 100)
}

const toggle = () => {
  if (props.disabled) return
  visible.value = !visible.value
}

const handleClickOutside = (e: Event) => {
  if (triggerRef.value && !triggerRef.value.contains(e.target as Node) &&
      popoverRef.value && !popoverRef.value.contains(e.target as Node)) {
    hide()
  }
}

function handleKeyDown(e: KeyboardEvent) {
  if (e.key === 'Escape') hide()
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
  document.addEventListener('keydown', handleKeyDown)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
  document.removeEventListener('keydown', handleKeyDown)
})
</script>

<template>
  <span
    ref="triggerRef"
    class="popover-trigger"
    @mouseenter="show"
    @mouseleave="hide"
    @focus="show"
    @blur="hide"
    @click.stop="toggle"
  >
    <slot />
    <Transition name="popover-fade">
      <div
        v-show="visible"
        class="popover"
        :class="placement"
        role="tooltip"
        :style="popoverStyle"
      >
        <div class="popover-arrow"></div>
        <div class="popover-content">{{ content }}</div>
      </div>
    </Transition>
  </span>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

interface Props {
  content: string
  placement?: 'top' | 'bottom' | 'left' | 'right'
  trigger?: 'hover' | 'click' | 'focus'
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  placement: 'top',
  disabled: false
})

const visible = ref(false)
const popoverRef = ref<HTMLElement | null>(null)
const triggerRef = ref<HTMLElement | null>(null)
let showTimeout: number | null = null
let hideTimeout: number | null = null

const show = () => {
  if (props.disabled) return
  clearTimeout(hideTimeout)
  showTimeout = window.setTimeout(() => {
    visible.value = true
  }, 100)
}

const hide = () => {
  clearTimeout(showTimeout)
  hideTimeout = window.setTimeout(() => {
    visible.value = false
  }, 100)
}

const toggle = () => {
  if (props.disabled) return
  visible.value = !visible.value
}

const handleClickOutside = (e: Event) => {
  if (triggerRef.value && !triggerRef.value.contains(e.target as Node) &&
      popoverRef.value && !popoverRef.value.contains(e.target as Node)) {
    hide()
  }
}

const handleKeyDown = (e: KeyboardEvent) => {
  if (e.key === 'Escape') hide()
}

const popoverStyle = computed(() => {
  const styles: Record<string, string> = {}
  if (triggerRef.value) {
    const rect = triggerRef.value.getBoundingClientRect()
    switch (props.placement) {
      case 'top':
        styles.top = `${rect.top - 8}px`
        styles.left = `${rect.left + rect.width / 2}px`
        break
      case 'bottom':
        styles.top = `${rect.bottom + 8}px`
        styles.left = `${rect.left + rect.width / 2}px`
        break
      case 'left':
        styles.top = `${rect.top + rect.height / 2}px`
        styles.left = `${rect.left - 8}px`
        break
      case 'right':
        styles.top = `${rect.top + rect.height / 2}px`
        styles.left = `${rect.right + 8}px`
        break
    }
  }
  return styles
</script>

<template>
  <span
    ref="triggerRef"
    class="popover-trigger"
    @mouseenter="show"
    @mouseleave="hide"
    @focus="show"
    @blur="hide"
    @click.stop="toggle"
  >
    <slot />
    <Transition name="popover-fade">
      <div
        v-show="visible"
        class="popover"
        :class="placement"
        role="tooltip"
        :style="popoverStyle"
      >
        <div class="popover-arrow"></div>
        <div class="popover-content">{{ content }}</div>
      </div>
    </Transition>
  </span>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'

interface Props {
  content: string
  placement?: 'top' | 'bottom' | 'left' | 'right'
  trigger?: 'hover' | 'click' | 'focus'
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  placement: 'top',
  disabled: false
})

const visible = ref(false)
const popoverRef = ref<HTMLElement | null>(null)
const triggerRef = ref<HTMLElement | null>(null)
let showTimeout: number | null = null
let hideTimeout: number | null = null

const show = () => {
  if (props.disabled) return
  clearTimeout(hideTimeout)
  showTimeout = window.setTimeout(() => {
    visible.value = true
  }, 100)
}

const hide = () => {
  clearTimeout(showTimeout)
  hideTimeout = window.setTimeout(() => {
    visible.value = false
  }, 100)
}

const toggle = () => {
  if (props.disabled) return
  visible.value = !visible.value
}

const handleClickOutside = (e: Event) => {
  if (triggerRef.value && !triggerRef.value.contains(e.target as Node) &&
      popoverRef.value && !popoverRef.value.contains(e.target as Node)) {
    hide()
  }
}

const handleKeyDown = (e: KeyboardEvent) => {
  if (e.key === 'Escape') hide()
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
  document.addEventListener('keydown', handleKeyDown)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
  document.removeEventListener('keydown', handleKeyDown)
})
</script>

<style scoped>
.popover-trigger {
  display: inline-block;
  cursor: help;
}

.popover {
  position: absolute;
  z-index: 1000;
  max-width: 280px;
  font-size: 12px;
  line-height: 1.5;
  pointer-events: none;
}

.popover-content {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 8px 12px;
  color: var(--text);
  font-size: 12px;
  box-shadow: var(--shadow-lg);
  white-space: normal;
}

.popover-arrow {
  position: absolute;
  width: 8px;
  height: 8px,
  background: var(--bg-elevated)
  border: 1px solid var(--border)
  border-right: none
  border-bottom: none
  transform: rotate(45deg)
}

.popover-top .popover-arrow {
  bottom: -4px
  left: 50%
  transform: translateX(-50%) rotate(45deg)
}

.popover-bottom .popover-arrow {
  top: -4px
  left: 50%
  transform: translateX(-50%) rotate(45deg)
}

.popover-left .popover-arrow {
  right: -4px
  top: 50%
  transform: translateY(-50%) rotate(45deg)
}

.popover-right .popover-arrow {
  left: -4px
  top: 50%
  transform: translateY(-50%) rotate(45deg)
}

.popover-fade-enter-active,
.popover-fade-leave-active {
  transition: opacity 0.15s ease, transform 0.15s ease
}

.popover-fade-enter-from,
.popover-fade-leave-to {
  opacity: 0
  transform: scale(0.9)
}

.popover-fade-enter-to,
.popover-fade-leave-from {
  opacity: 1
  transform: scale(1)
}
</style>