<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  item: {
    id: string
    card_id: string
    card_name: string
    card_set_id: string
    card_set_name: string
    card_number: string
    card_rarity: string
    card_type?: string
    image_url?: string
    condition: string
    quantity: number
    foil: boolean
    signed: boolean
    graded: boolean
    current_market_price?: number
  }
  clickable?: boolean
  showActions?: boolean
  removable?: boolean
  onRemove?: (id: string) => void
}

const props = withDefaults(defineProps<Props>(), {
  clickable: true,
  showActions: false,
  removable: false
})

const typeColor = computed(() => {
  const colors: Record<string, string> = {
    Fire: '#f08030', Water: '#6890f0', Grass: '#78c850', Electric: '#f8d030',
    Psychic: '#f85888', Ice: '#98d8d8', Dragon: '#7038f8', Dark: '#705848',
    Fairy: '#ee99ac', Normal: '#a8a878', Fighting: '#c03028', Poison: '#a040a0',
    Ground: '#e0c068', Flying: '#a890f0', Bug: '#a8b820', Rock: '#b8a038',
    Ghost: '#705898', Steel: '#b8b8d0', Fairy: '#ee99ac'
  }
  return colors[props.item.card_type || 'Normal'] || '#a8a878'
})

function formatPrice(price?: number) {
  if (!price) return '—'
  return '€' + Number(price).toFixed(2)
}
</script>

<template>
  <article class="card-tile" :class="{ 'card-clickable': clickable }" @click="$emit('click')">
    <div class="card-image">
      <img v-if="item.image_url" :src="item.image_url" :alt="item.card_name" loading="lazy">
      <template v-else>
        <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <rect x="2" y="4" width="20" height="16" rx="2"/>
        </svg>
      </template>
      <span class="card-type-badge" :style="{background: typeColor}">{{ item.card_type || 'Normal' }}</span>
      <span class="card-rarity">{{ item.card_rarity || 'Common' }}</span>
      <span v-if="item.foil" class="card-foil-badge">Foil</span>
      <span v-if="item.graded" class="card-graded-badge">Graded</span>
    </div>
    <div class="card-info">
      <h3 class="card-name">{{ item.card_name }}</h3>
      <div class="card-set"><span></span>{{ item.card_set_name }} #{{ item.card_number }}</div>
    </div>
    <div class="card-footer">
      <span class="card-price">{{ item.current_market_price ? '€' + Number(item.current_market_price).toFixed(2) : '—' }}</span>
      <span class="card-condition">{{ item.condition }}</span>
    </div>
  </article>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  item: {
    id: string
    card_id: string
    card_name: string
    card_set_id: string
    card_set_name: string
    card_number: string
    card_rarity: string
    card_type?: string
    image_url?: string
    condition: string
    quantity: number
    foil: boolean
    signed: boolean
    graded: boolean
    current_market_price?: number
  }
  clickable?: boolean
  showActions?: boolean
  removable?: boolean
  onRemove?: (id: string) => void
}

const props = withDefaults(defineProps<Props>(), {
  clickable: true,
  showActions: false,
  removable: false
})

const typeColor = computed(() => {
  const colors: Record<string, string> = {
    Fire: '#f08030', Water: '#6890f0', Grass: '#78c850', Electric: '#f8d030',
    Psychic: '#f85888', Ice: '#98d8d8', Dragon: '#7038f8', Dark: '#705848',
    Fairy: '#ee99ac', Normal: '#a8a878', Fighting: '#c03028', Poison: '#a040a0',
    Ground: '#e0c068', Flying: '#a890f0', Bug: '#a8b820', Rock: '#b8a038',
    Ghost: '#705898', Steel: '#b8b8d0', Fairy: '#ee99ac'
  }
  return colors[props.item.card_type || 'Normal'] || '#a8a878'
}
</script>

<style scoped>
.card-tile {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
  transition: var(--transition);
  display: flex;
  flex-direction: column;
  cursor: default;
}

.card-tile.card-clickable {
  cursor: pointer;
}

.card-tile:hover {
  border-color: var(--accent);
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
}

.card-image {
  aspect-ratio: 3/4;
  background: linear-gradient(135deg, var(--surface-hover) 0%, var(--bg-elevated) 100%);
  display: grid;
  place-items: center;
  position: relative;
  overflow: hidden;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.4s ease;
}

.card-tile:hover .card-image img {
  transform: scale(1.05);
}

.card-type-badge {
  position: absolute;
  top: 8px;
  left: 8px;
  padding: 3px 8px;
  border-radius: 100px;
  font-size: 9px;
  font-weight: 700;
  text-transform: uppercase;
  color: #fff;
  box-shadow: 0 2px 8px rgba(0,0,0,0.3);
  z-index: 1;
}

.card-rarity {
  position: absolute;
  top: 8px;
  right: 8px;
  padding: 2px 7px;
  border-radius: 100px;
  font-size: 8px;
  font-weight: 700;
  text-transform: uppercase;
  background: rgba(0,0,0,0.7);
  color: var(--accent);
  backdrop-filter: blur(4px);
}

.card-foil-badge {
  position: absolute;
  bottom: 8px;
  left: 8px;
  padding: 2px 6px;
  border-radius: 100px;
  font-size: 8px;
  font-weight: 700;
  text-transform: uppercase;
  background: linear-gradient(135deg, var(--accent), var(--accent-dim));
  color: var(--black);
  font-weight: 700;
}

.card-graded-badge {
  position: absolute;
  bottom: 8px;
  right: 8px;
  padding: 2px 6px;
  border-radius: 100px;
  font-size: 8px;
  font-weight: 700;
  text-transform: uppercase;
  background: rgba(0,0,0,0.7);
  color: var(--accent);
  backdrop-filter: blur(4px);
}

.card-info {
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
}

.card-name {
  font-size: 13px;
  font-weight: 700;
  color: var(--text);
  line-height: 1.3;
}

.card-set {
  font-size: 10px;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 5px;
}

.card-set::before {
  content: '';
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: var(--text-dim);
}

.card-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 14px 14px;
}

.card-price {
  font-size: 13px;
  font-weight: 700;
  color: var(--accent);
  font-family: 'Press Start 2P', monospace;
  font-size: 11px;
}

.card-condition {
  font-size: 9px;
  padding: 2px 7px;
  background: var(--bg-elevated);
  border: 1px solid var(--border);
  border-radius: 100px;
  color: var(--text-muted);
}
</style>