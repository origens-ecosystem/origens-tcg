export function formatCurrency(amount: number, currency: string = 'EUR', locale: string = 'ca-ES'): string {
  return new Intl.NumberFormat(locale, {
    style: 'currency',
    currency,
    minimumFractionDigits: 2,
    maximumFractionDigits: 2
  }).format(amount)
}

export function formatNumber(num: number, locale: string = 'ca-ES'): string {
  return new Intl.NumberFormat(locale).format(num)
}

export function formatDate(date: string | Date, locale: string = 'ca-ES', options?: Intl.DateTimeFormatOptions): string {
  const d = typeof date === 'string' ? new Date(date) : date
  return new Intl.DateTimeFormat(locale, {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    ...options
  }).format(d)
}

export function formatDateTime(date: string | Date, locale: string = 'ca-ES'): string {
  return formatDate(date, locale, {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

export function formatRelativeTime(date: string | Date, locale: string = 'ca-ES'): string {
  const d = typeof date === 'string' ? new Date(date) : date
  const now = new Date()
  const diffMs = now.getTime() - d.getTime()
  const diffSecs = Math.floor(diffMs / 1000)
  const diffMins = Math.floor(diffSecs / 60)
  const diffHours = Math.floor(diffMins / 60)
  const diffDays = Math.floor(diffHours / 24)

  if (diffSecs < 60) return 'fa uns segons'
  if (diffMins < 60) return `fa ${diffMins} minuts`
  if (diffHours < 24) return `fa ${diffHours} hores`
  if (diffDays < 7) return `fa ${diffDays} dies`
  if (diffDays < 30) return `fa ${Math.floor(diffDays / 7)} setmanes`
  if (diffDays < 365) return `fa ${Math.floor(diffDays / 30)} mesos`
  return `fa ${Math.floor(diffDays / 365)} anys`
}

export function slugify(text: string): string {
  return text
    .toLowerCase()
    .trim()
    .replace(/[^\w\s-]/g, '')
    .replace(/[\s_-]+/g, '-')
    .replace(/^-+|-+$/g, '')
}

export function truncate(text: string, maxLength: number, suffix: string = '...'): string {
  if (text.length <= maxLength) return text
  return text.slice(0, maxLength - suffix.length) + suffix
}

export function capitalize(text: string): string {
  return text.charAt(0).toUpperCase() + text.slice(1).toLowerCase()
}

export function capitalizeWords(text: string): string {
  return text
    .split(' ')
    .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
    .join(' ')
}

export function generateId(): string {
  return `${Date.now()}-${Math.random().toString(36).substr(2, 9)}`
}

export function debounce<T extends (...args: any[]) => any>(
  fn: T,
  delay: number
): (...args: Parameters<T>) => void {
  let timeoutId: ReturnType<typeof setTimeout>
  return (...args: Parameters<T>) => {
    clearTimeout(timeoutId)
    timeoutId = setTimeout(() => fn(...args), delay)
  }
}

export function throttle<T extends (...args: any[]) => any>(
  fn: T,
  limit: number
): (...args: Parameters<T>) => void {
  let inThrottle = false
  return (...args: Parameters<T>) => {
    if (!inThrottle) {
      fn(...args)
      inThrottle = true
      setTimeout(() => (inThrottle = false), limit)
    }
  }
}

export function deepClone<T>(obj: T): T {
  return JSON.parse(JSON.stringify(obj))
}

export function isEmpty(obj: any): boolean {
  if (obj === null || obj === undefined) return true
  if (Array.isArray(obj)) return obj.length === 0
  if (typeof obj === 'object') return Object.keys(obj).length === 0
  if (typeof obj === 'string') return obj.trim() === ''
  return false
}

export function groupBy<T>(array: T[], key: keyof T | ((item: T) => string)): Record<string, T[]> {
  return array.reduce((groups, item) => {
    const key = typeof key === 'function' ? key(item) : item[key]
    const keyStr = String(key)
    if (!groups[keyStr]) groups[keyStr] = []
    groups[keyStr].push(item)
    return groups
  }, {} as Record<string, T[]>)
}

export function sortBy<T>(array: T[], key: keyof T | ((item: T) => any), order: 'asc' | 'desc' = 'asc'): T[] {
  return [...array].sort((a, b) => {
    const aVal = typeof key === 'function' ? key(a) : a[key]
    const bVal = typeof key === 'function' ? key(b) : b[key]
    if (aVal < bVal) return order === 'asc' ? -1 : 1
    if (aVal > bVal) return order === 'asc' ? 1 : -1
    return 0
  })
}

export function uniqueBy<T>(array: T[], key: keyof T | ((item: T) => any)): T[] {
  const seen = new Set()
  return array.filter(item => {
    const keyVal = typeof key === 'function' ? key(item) : item[key]
    if (seen.has(keyVal)) return false
    seen.add(keyVal)
    return true
  })
}

export function chunkArray<T>(array: T[], size: number): T[][] {
  const chunks: T[][] = []
  for (let i = 0; i < array.length; i += size) {
    chunks.push(array.slice(i, i + size))
  }
  return chunks
}

export function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms))
}

export function retry<T>(
  fn: () => Promise<T>,
  retries: number = 3,
  delay: number = 1000
): Promise<T> {
  return fn().catch(err => {
    if (retries <= 0) throw err
    return new Promise(resolve => setTimeout(resolve, delay))
      .then(() => retry(fn, retries - 1, delay * 2))
  }
}

export function parseQueryString(query: string): Record<string, string> {
  const params = new URLSearchParams(query)
  const result: Record<string, string> = {}
  for (const [key, value] of params.entries()) {
    result[key] = value
  }
  return result
}

export function buildQueryString(params: Record<string, any>): string {
  const searchParams = new URLSearchParams()
  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      searchParams.append(key, String(value))
    }
  }
  return searchParams.toString()
}

export function downloadFile(content: string | Blob, filename: string, mimeType: string = 'application/octet-stream') {
  const blob = content instanceof Blob ? content : new Blob([content], { type: mimeType })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = filename
  document.body.appendChild(link)
  link.click()
  document.body.removeChild(link)
  URL.revokeObjectURL(url)
}

export function copyToClipboard(text: string): Promise<void> {
  return navigator.clipboard.writeText(text)
}

export function getFileExtension(filename: string): string {
  return filename.slice((filename.lastIndexOf('.') - 1 >>> 0) + 2)
}

export function formatFileSize(bytes: number): string {
  if (bytes === 0) return '0 Bytes'
  const k = 1024
  const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
}

export function getColorForType(type: string): string {
  const colors: Record<string, string> = {
    Normal: '#a8a878',
    Fire: '#f08030',
    Water: '#6890f0',
    Electric: '#f8d030',
    Grass: '#78c850',
    Ice: '#98d8d8',
    Fighting: '#c03028',
    Poison: '#a040a0',
    Ground: '#e0c068',
    Flying: '#a890f0',
    Psychic: '#f85888',
    Bug: '#a8b820',
    Rock: '#b8a038',
    Ghost: '#705898',
    Dragon: '#7038f8',
    Dark: '#705848',
    Steel: '#b8b8d0',
    Fairy: '#ee99ac'
  }
  return colors[type] || '#a8a878'
}

export function getRarityColor(rarity: string): string {
  const colors: Record<string, string> = {
    Common: '#a8a878',
    Uncommon: '#6890f0',
    Rare: '#f08030',
    'Rare Holo': '#f8d030',
    'Rare Ultra': '#7038f8',
    'Rare Secret': '#f85888',
    'Rare Rainbow': '#ee99ac',
    'Rare Shiny': '#f8d030',
    'Rare Shiny GX': '#f8d030',
    'Rare V': '#f08030',
    'Rare VMAX': '#f08030',
    'Rare VSTAR': '#f85888',
    Promo: '#ee99ac',
    Special: '#7038f8'
  }
  return colors[rarity] || '#a8a878'
}

export function getConditionColor(condition: string): string {
  const colors: Record<string, string> = {
    Mint: '#4ade80',
    'Near Mint': '#22c55e',
    Excellent: '#84cc16',
    Good: '#eab308',
    'Light Played': '#f97316',
    Played: '#f97316',
    Poor: '#ef4444'
  }
  return colors[condition] || '#6b7280'
}

export function getRarityOrder(rarity: string): number {
  const order: Record<string, number> = {
    Common: 1,
    Uncommon: 2,
    Rare: 3,
    'Rare Holo': 4,
    'Rare Ultra': 5,
    'Rare Secret': 6,
    'Rare Rainbow': 7,
    'Rare Shiny': 8,
    'Rare Shiny GX': 9,
    'Rare V': 10,
    'Rare VMAX': 11,
    'Rare VSTAR': 12,
    Promo: 13,
    Special: 14
  }
  return order[rarity] || 99
}

export function getConditionOrder(condition: string): number {
  const order: Record<string, number> = {
    Mint: 1,
    'Near Mint': 2,
    Excellent: 3,
    Good: 4,
    'Light Played': 5,
    Played: 6,
    Poor: 7
  }
  return order[condition] || 99
}