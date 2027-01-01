<template>
  <div class="ribbon-group style-group">
    <div class="group-body style-body">
      <div class="ribbon-row style-row">
        <el-tooltip content="描边颜色" placement="bottom" :show-after="250">
          <span class="color-control">
            <svg class="control-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.Stroke)"></use>
            </svg>
            <el-color-picker
              v-model="form.strokeStyle"
              show-alpha
              size="small"
              @update:model-value="onStrokeColorChange"
            />
          </span>
        </el-tooltip>

        <el-tooltip content="填充颜色" placement="bottom" :show-after="250">
          <span class="color-control">
            <svg class="control-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.Fill)"></use>
            </svg>
            <el-color-picker
              v-model="form.fillStyle"
              show-alpha
              size="small"
              @update:model-value="onFillColorChange"
            />
          </span>
        </el-tooltip>

        <el-tooltip content="线条类型" placement="bottom" :show-after="250">
          <span class="field-control">
            <svg class="control-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.LineType)"></use>
            </svg>
            <el-select
              v-model="form.lineType"
              size="small"
              class="ctl-line-type"
              @change="applyShapeStyle"
            >
              <el-option label="实线" value="solid" />
              <el-option label="虚线" value="dashed" />
            </el-select>
          </span>
        </el-tooltip>
      </div>

      <div class="ribbon-row style-row">
        <el-tooltip content="线条粗细" placement="bottom" :show-after="250">
          <div class="slider-control">
            <svg class="control-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.LineWidth)"></use>
            </svg>
            <el-slider
              v-model="form.lineWidth"
              :min="1"
              :max="24"
              :step="1"
              size="small"
              class="ctl-slider"
              @change="applyShapeStyle"
            />
            <span class="value-display">{{ form.lineWidth }}</span>
          </div>
        </el-tooltip>

        <el-tooltip content="透明度" placement="bottom" :show-after="250">
          <div class="slider-control">
            <svg class="control-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.Opacity)"></use>
            </svg>
            <el-slider
              v-model="form.globalAlpha"
              :min="0"
              :max="1"
              :step="0.05"
              size="small"
              class="ctl-slider alpha"
              @change="applyShapeStyle"
            />
            <span class="value-display alpha-value">{{ form.globalAlpha.toFixed(1) }}</span>
          </div>
        </el-tooltip>
      </div>
    </div>
    <span class="group-label">样式</span>
  </div>
</template>

<script setup lang="ts">
import { IconId, spriteIconHref } from '@/icons/registry'
import { useStyleForm } from '@/composables/useStyleForm'

const { form, applyShapeStyle } = useStyleForm()

function onStrokeColorChange(val: string | null) {
  if (typeof val === 'string' && val) form.strokeStyle = val
  applyShapeStyle()
}

function onFillColorChange(val: string | null) {
  if (typeof val === 'string' && val) form.fillStyle = val
  applyShapeStyle()
}
</script>

<style scoped>
.style-body {
  gap: 4px;
}

.color-control,
.field-control {
  display: inline-flex;
  align-items: center;
  gap: 2px;
  height: 30px;
  padding: 0 4px 0 6px;
  box-sizing: border-box;
  border: 1px solid var(--editor-glass-chip-border);
  border-radius: 6px;
  background: var(--editor-glass-chip);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
}

.field-control {
  padding-right: 2px;
  gap: 4px;
}

.ctl-line-type {
  width: 74px;
}

.control-icon {
  width: 15px;
  height: 15px;
  flex-shrink: 0;
  color: var(--editor-glass-text-muted);
}

.slider-control {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  height: 30px;
  padding: 0 8px 0 6px;
  box-sizing: border-box;
  border: 1px solid var(--editor-glass-chip-border);
  border-radius: 6px;
  background: var(--editor-glass-chip);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
}

.ctl-slider {
  width: 88px;
}

.ctl-slider.alpha {
  width: 76px;
}

.value-display {
  min-width: 16px;
  font-size: 11px;
  line-height: 1;
  color: var(--editor-glass-text-muted);
  text-align: right;
  font-variant-numeric: tabular-nums;
}

.value-display.alpha-value {
  min-width: 22px;
}
</style>
