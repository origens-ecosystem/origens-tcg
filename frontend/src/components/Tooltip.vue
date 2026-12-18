<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

interface Props {
  content: string
  placement?: 'top' | 'bottom' | 'left' | 'right'
  trigger?: 'hover' | 'click' | 'focus'
  delay?: number
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  placement: 'top',
  trigger: 'hover',
  delay: 200
})

const visible = ref(false)
const tooltipRef = ref<HTMLElement | null>(null)
const triggerRef = ref<HTMLElement | null>(null)
let showTimeout: number | null = null
let hideTimeout: number | null = null

function show() {
  if (props.disabled) return
  clearTimeout(hideTimeout)
  showTimeout = window.setTimeout(() => {
    visible.value = true
  }, props.delay)
}

function hide() {
  clearTimeout(showTimeout)
  hideTimeout = window.setTimeout(() => {
    visible.value = false
  }, 100)
}

function handleKeyDown(e: KeyboardEvent) {
  if (e.key === 'Escape' || e.key === 'Tab') {
    hide()
  }
}

onMounted(() => {
  document.addEventListener('keydown', handleKeyDown)
})

onUnmounted(() => {
  document.removeEventListener('keydown', handleKeyDown)
})
</script>

<template>
  <span
    ref="triggerRef"
    class="tooltip-trigger"
    @mouseenter="show"
    @mouseleave="hide"
    @focus="show"
    @blur="hide"
    @click.stop="visible = !visible"
  >
    <slot />
    <Transition name="tooltip-fade">
      <div
        v-show="visible"
        class="tooltip"
        :class="placement"
        role="tooltip"
        :style="tooltipStyle"
      >
        <div class="tooltip-arrow"></div>
        <div class="tooltip-content">{{ content }}</div>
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
const triggerRef = ref<HTMLElement | null>(null)
const tooltipRef = ref<HTMLElement | null>(null)
let hideTimeout: number | null = null
let showTimeout: number | null = null

const show = () => {
  if (props.disabled) return
  tooltip.value = true
}

const hide = () => {
  tooltip.value = false
}

const toggle = () => {
  tooltip.value = !tooltip.value
}

const handleClickOutside = (e: Event) => {
  if (triggerRef.value && !triggerRef.value.contains(e.target as Node) &&
      tooltipRef.value && !tooltipRef.value.contains(e.target as Node)) {
    hide()
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<template>
  <span
    ref="triggerRef"
    class="tooltip-trigger"
    @mouseenter="show"
    @mouseleave="hide"
    @focus="show"
    @blur="hide"
    @click.stop="toggle"
  >
    <slot />
    <Transition name="tooltip-fade">
      <div
        v-show="visible"
        class="tooltip"
        :class="placement"
        role="tooltip"
      >
        <div class="tooltip-arrow"></div>
        <div class="tooltip-content">{{ content }}</div>
      </div>
    </Transition>
  </span>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'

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
const triggerRef = ref<HTMLElement | null>(null)
const tooltipRef = ref<HTMLElement | null>(null)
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
  tooltip.value = !tooltip.value
}

const handleClickOutside = (e: Event) => {
  if (triggerRef.value && !triggerRef.value.contains(e.target as Node) &&
      tooltipRef.value && !tooltipRef.value.contains(e.target as Node)) {
    hide()
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<style scoped>
.tooltip-trigger {
  display: inline-block;
  cursor: help;
}

.tooltip {
  position: absolute;
  z-index: 1000;
  max-width: 280px;
  font-size: 12px;
  line-height: 1.5;
  pointer-events: none;
}

.tooltip-content {
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 8px 12px;
  color: var(--text);
  font-size: 12px;
  box-shadow: var(--shadow-lg);
  white-space: normal;
}

.tooltip-arrow {
  position: absolute;
  width: 8px;
  height: 8px;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-right: none;
  border-bottom: none;
  transform: rotate(45deg);
}

.tooltip-top .tooltip-arrow {
  bottom: -4px;
  left: 50%;
  transform: translateX(-50%) rotate(45deg);
}

.tooltip-bottom .tooltip-arrow {
  top: -4px;
  left: 50%;
  transform: translateX(-50%) rotate(45deg);
}

.tooltip-left .tooltip-arrow {
  right: -4px;
  top: 50%;
  transform: translateY(-50%) rotate(45deg);
}

.tooltip-right .tooltip-arrow {
  left: -4px;
  top: 50%;
  transform: translateY(-50%) rotate(45deg);
}

.tooltip-fade-enter-active,
.tooltip-fade-leave-active {
  transition: opacity 0.15s ease, transform 0.15s ease;
}

.tooltip-fade-enter-from,
.tooltip-fade-leave-to {
  opacity: 0;
  transform: scale(0.9);
}

.tooltip-fade-enter-to,
.tooltip-fade-leave-from {
  opacity: 1;
  transform: scale(1);
}
</style>