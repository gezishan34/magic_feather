<template>
  <div class="ribbon-group font-group">
    <div class="group-body font-body">
      <div class="ribbon-row font-row">
        <el-select
          v-model="form.fontFamily"
          placeholder="字体"
          filterable
          allow-create
          size="small"
          class="ctl-font-family"
          :disabled="!isTextSelected"
          @change="applyTextStyle"
        >
          <el-option
            v-for="opt in fontOptions"
            :key="opt.value"
            :label="opt.label"
            :value="opt.value"
          />
        </el-select>

        <el-tooltip content="字号" placement="bottom" :show-after="250">
          <el-input-number
            v-model="form.fontSize"
            :min="8"
            :max="200"
            :step="1"
            size="small"
            class="ctl-font-size"
            controls-position="right"
            :disabled="!isTextSelected"
            @change="applyTextStyle"
          />
        </el-tooltip>
      </div>

      <div class="ribbon-row font-row">
        <IconButton label="加粗" :active="form.bold" :disabled="!isTextSelected" @click="toggleBold">
          <b class="glyph">B</b>
        </IconButton>
        <IconButton
          label="斜体"
          :active="form.italic"
          :disabled="!isTextSelected"
          @click="toggleItalic"
        >
          <i class="glyph italic">I</i>
        </IconButton>

        <IconButton
          :icon="IconId.TextAlignLeft"
          label="左对齐"
          :active="form.textAlign === TextAlignType.Left"
          :disabled="!isTextSelected"
          @click="setTextAlign(TextAlignType.Left)"
        />
        <IconButton
          :icon="IconId.TextAlignCenter"
          label="居中"
          :active="form.textAlign === TextAlignType.Center"
          :disabled="!isTextSelected"
          @click="setTextAlign(TextAlignType.Center)"
        />
        <IconButton
          :icon="IconId.TextAlignRight"
          label="右对齐"
          :active="form.textAlign === TextAlignType.Right"
          :disabled="!isTextSelected"
          @click="setTextAlign(TextAlignType.Right)"
        />

        <el-tooltip content="字符间距" placement="bottom" :show-after="250">
          <el-input-number
            v-model="form.letterSpacing"
            :min="0"
            :max="3"
            :step="0.05"
            :precision="2"
            size="small"
            class="ctl-letter"
            controls-position="right"
            :disabled="!isTextSelected"
            @change="applyTextStyle"
          />
        </el-tooltip>

        <el-tooltip content="文字颜色" placement="bottom" :show-after="250">
          <span class="color-control">
            <svg class="control-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.TextColor)"></use>
            </svg>
            <el-color-picker
              v-model="form.fillStyle"
              show-alpha
              size="small"
              :disabled="!isTextSelected"
              @update:model-value="onTextColorChange"
            />
          </span>
        </el-tooltip>
      </div>
    </div>
    <span class="group-label">字体和段落</span>
  </div>
</template>

<script setup lang="ts">
import IconButton from '@/components/common/IconButton.vue'
import { IconId, spriteIconHref } from '@/icons/registry'
import { useStyleForm } from '@/composables/useStyleForm'
import { TextAlignType } from '@/rainbow/dist/enum/style.js'

const {
  form,
  isTextSelected,
  applyTextStyle,
  toggleBold,
  toggleItalic,
  setTextAlign,
} = useStyleForm()

function onTextColorChange(val: string | null) {
  if (typeof val === 'string' && val) form.fillStyle = val
  applyTextStyle()
}

const fontOptions = [
  { label: '微软雅黑', value: '"Microsoft YaHei", sans-serif' },
  { label: '宋体', value: 'SimSun, serif' },
  { label: '黑体', value: 'SimHei, sans-serif' },
  { label: 'Arial', value: 'Arial, sans-serif' },
  { label: 'sans-serif', value: 'sans-serif' },
]
</script>

<style scoped>
.font-body {
  gap: 4px;
}

.ctl-font-family {
  width: 116px;
}

.ctl-font-size {
  width: 84px;
}

.ctl-letter {
  width: 72px;
}

.color-control {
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

.control-icon {
  width: 15px;
  height: 15px;
  color: var(--editor-glass-text-muted);
}
</style>
