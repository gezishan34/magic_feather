<template>
  <el-tooltip
    :content="label"
    :placement="placement"
    :show-after="250"
    :disabled="disabled || !label"
  >
    <span class="icon-btn-tip-wrap">
      <button
        type="button"
        class="icon-btn"
        :class="{ active, 'is-disabled': disabled }"
        :disabled="disabled"
        :aria-label="label"
        :aria-pressed="active ? 'true' : undefined"
        @click.stop="emit('click', $event)"
      >
        <slot>
          <svg v-if="icon" class="icon-svg" aria-hidden="true">
            <use :xlink:href="spriteIconHref(icon)"></use>
          </svg>
        </slot>
      </button>
    </span>
  </el-tooltip>
</template>

<script setup lang="ts">
import { type SpriteIconId, spriteIconHref } from '@/icons/registry'

withDefaults(
  defineProps<{
    label: string
    icon?: SpriteIconId
    active?: boolean
    disabled?: boolean
    placement?: 'top' | 'bottom' | 'left' | 'right'
  }>(),
  {
    active: false,
    disabled: false,
    placement: 'bottom',
  },
)

const emit = defineEmits<{
  (e: 'click', event: MouseEvent): void
}>()
</script>

<style scoped>
.icon-btn-tip-wrap {
  display: inline-flex;
}

.icon-btn {
  width: 32px;
  height: 32px;
  padding: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: var(--editor-glass-chip);
  border: 1px solid var(--editor-glass-chip-border);
  border-radius: 6px;
  color: var(--editor-glass-text);
  cursor: pointer;
  transition: background-color 0.18s ease, border-color 0.18s ease, color 0.18s ease,
    box-shadow 0.18s ease, transform 0.18s ease;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
  flex-shrink: 0;
  line-height: 1;
}

.icon-btn:hover:not(:disabled) {
  background: #eff6ff;
  border-color: rgba(37, 99, 235, 0.35);
  color: var(--editor-glass-accent);
  transform: translateY(-1px);
}

.icon-btn:active:not(:disabled) {
  transform: translateY(0);
  background: rgba(255, 255, 255, 0.45);
}

.icon-btn.active,
.icon-btn.active:hover:not(:disabled) {
  background: #2563eb;
  border-color: rgba(96, 165, 250, 0.65);
  color: #fff;
  box-shadow:
    0 2px 12px rgba(37, 99, 235, 0.28),
    inset 0 1px 0 rgba(255, 255, 255, 0.22);
}

.icon-btn.active:hover:not(:disabled) {
  background: #1d4ed8;
}

.icon-btn.is-disabled,
.icon-btn:disabled {
  opacity: 0.42;
  cursor: not-allowed;
  transform: none;
}

.icon-svg {
  width: 18px;
  height: 18px;
  display: block;
  overflow: visible;
}

.icon-btn :deep(.glyph) {
  font-size: 15px;
  font-weight: 800;
  line-height: 1;
  font-family: 'Times New Roman', 'Microsoft YaHei', serif;
}

.icon-btn :deep(.glyph.italic) {
  font-style: italic;
}

@media (prefers-color-scheme: light) {
  .icon-btn {
    background: var(--editor-glass-chip);
  }
}
</style>
