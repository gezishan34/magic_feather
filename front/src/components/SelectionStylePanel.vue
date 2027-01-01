<template>
  <header
    v-show="showPanel"
    class="selection-toolbar"
    role="toolbar"
    aria-label="选中图元样式"
  >
    <div class="toolbar-inner">
      <div class="toolbar-group text-group" :class="{ disabled: !isTextSelected }">
        <el-select
          v-model="form.fontFamily"
          placeholder="字体"
          filterable
          allow-create
          size="small"
          class="ctl-font-family"
          :disabled="!isTextSelected"
          @change="applyToSelection"
        >
          <el-option
            v-for="opt in fontOptions"
            :key="opt.value"
            :label="opt.label"
            :value="opt.value"
          />
        </el-select>

        <el-input-number
          v-model="form.fontSize"
          :min="8"
          :max="200"
          :step="1"
          size="small"
          class="ctl-font-size"
          controls-position="right"
          :disabled="!isTextSelected"
          @change="applyToSelection"
        />
        <span class="unit-suffix" :class="{ muted: !isTextSelected }">px</span>

        <el-button-group class="fmt-btns">
          <el-button
            size="small"
            :type="form.bold ? 'primary' : 'default'"
            :disabled="!isTextSelected"
            @click="toggleBold"
          >
            B
          </el-button>
          <el-button
            size="small"
            :type="form.italic ? 'primary' : 'default'"
            :disabled="!isTextSelected"
            @click="toggleItalic"
          >
            I
          </el-button>
        </el-button-group>

        <el-tooltip content="文字颜色（填充色）" placement="bottom">
          <span class="color-ctl">
            <el-color-picker
              v-model="form.fillStyle"
              show-alpha
              size="small"
              :disabled="!isTextSelected"
              @update:model-value="applyToSelection"
            />
          </span>
        </el-tooltip>

        <el-tooltip content="字符间距（em）" placement="bottom">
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
            @change="applyToSelection"
          />
        </el-tooltip>

        <el-select
          v-model="form.textAlign"
          placeholder="对齐"
          size="small"
          class="ctl-align"
          :disabled="!isTextSelected"
          @change="applyToSelection"
        >
          <el-option label="左对齐" :value="TextAlignType.Left" />
          <el-option label="居中" :value="TextAlignType.Center" />
          <el-option label="右对齐" :value="TextAlignType.Right" />
        </el-select>
      </div>

      <div class="divider-v" aria-hidden="true" />

      <div class="toolbar-group shape-group">
        <el-tooltip content="填充" placement="bottom">
          <span class="color-ctl">
            <el-color-picker
              v-model="form.fillStyle"
              show-alpha
              size="small"
              @update:model-value="applyToSelection"
            />
          </span>
        </el-tooltip>

        <el-tooltip content="描边" placement="bottom">
          <span class="color-ctl">
            <el-color-picker
              v-model="form.strokeStyle"
              show-alpha
              size="small"
              @update:model-value="applyToSelection"
            />
          </span>
        </el-tooltip>

        <el-tooltip content="线条粗细" placement="bottom">
          <div class="ctl-line-width">
            <el-slider
              v-model="form.lineWidth"
              :min="1"
              :max="24"
              :step="1"
              :show-tooltip="true"
              size="small"
              @change="applyToSelection"
            />
            <span class="line-width-value">{{ form.lineWidth }}</span>
          </div>
        </el-tooltip>

        <el-select
          v-model="form.lineType"
          size="small"
          class="ctl-line-type"
          @change="applyToSelection"
        >
          <el-option label="实线" value="solid" />
          <el-option label="虚线" value="dashed" />
        </el-select>

        <el-tooltip content="不透明度" placement="bottom">
          <el-slider
            v-model="form.globalAlpha"
            :min="0"
            :max="1"
            :step="0.05"
            class="ctl-alpha"
            @change="applyToSelection"
          />
        </el-tooltip>
      </div>
    </div>
  </header>
</template>

<script setup lang="ts">
/**
 * 选中图元样式：顶部固定横条；文本类控件仅在选中文字图元时可用。
 * stage 非响应式，用 rAF 刷新显隐；样式签名用定时器同步。
 */
import type { IElement, IStyle } from '@/rainbow'
import {
  ElementType,
  Global,
  MementoTitle,
  stage,
  Text,
} from '@/rainbow'
import { FontStyleType, FontWeightType, TextAlignType } from '@/rainbow/dist/enum/style.js'
import { onMounted, onUnmounted, reactive, ref } from 'vue'

type LineTypeUi = 'solid' | 'dashed'

interface StyleForm {
  fontFamily: string
  fontSize: number
  bold: boolean
  italic: boolean
  textAlign: TextAlignType
  letterSpacing: number
  strokeStyle: string
  fillStyle: string
  lineWidth: number
  lineType: LineTypeUi
  globalAlpha: number
}

const fontOptions = [
  { label: '微软雅黑', value: '"Microsoft YaHei", sans-serif' },
  { label: '宋体', value: 'SimSun, serif' },
  { label: '黑体', value: 'SimHei, sans-serif' },
  { label: 'Arial', value: 'Arial, sans-serif' },
  { label: 'sans-serif', value: 'sans-serif' },
]

const form = reactive<StyleForm>({
  fontFamily: '"Microsoft YaHei", sans-serif',
  fontSize: 16,
  bold: false,
  italic: false,
  textAlign: TextAlignType.Left,
  letterSpacing: 0,
  strokeStyle: '#000000',
  fillStyle: '#ffffff',
  lineWidth: 2,
  lineType: 'solid',
  globalAlpha: 1,
})

const applying = ref(false)
const showPanel = ref(false)
const isTextSelected = ref(false)

function lineDashToLineType(dash?: number[]): LineTypeUi {
  if (dash && dash.length > 0) {
    return 'dashed'
  }
  return 'solid'
}

function isBoldStyle(st: IStyle): boolean {
  const w = st.fontWeight
  if (w === FontWeightType.Bold || w === 700) {
    return true
  }
  return typeof w === 'string' && w.toLowerCase() === 'bold'
}

function isItalicStyle(st: IStyle): boolean {
  const s = st.fontStyle as FontStyleType | string | undefined
  if (s === FontStyleType.Italic || s === FontStyleType.Oblique) {
    return true
  }
  if (typeof s === 'string') {
    return s === 'italic' || s === 'oblique'
  }
  return false
}

function pullFromElement(el: IElement): void {
  const st = el.style ?? {}
  form.strokeStyle = normalizeColor(st.strokeStyle, '#000000')
  form.fillStyle = normalizeColor(st.fillStyle, el.type === ElementType.Text ? '#000000' : '#ffffff')
  form.lineWidth = typeof st.lineWidth === 'number' && st.lineWidth > 0 ? st.lineWidth : 2
  form.lineType = lineDashToLineType(st.lineDash)
  form.globalAlpha =
    typeof st.globalAlpha === 'number' && !Number.isNaN(st.globalAlpha) ? st.globalAlpha : 1

  if (el.type === ElementType.Text) {
    form.fontFamily = typeof st.fontFamily === 'string' && st.fontFamily ? st.fontFamily : '"Microsoft YaHei", sans-serif'
    form.fontSize = typeof st.fontSize === 'number' && st.fontSize > 0 ? st.fontSize : 16
    form.bold = isBoldStyle(st)
    form.italic = isItalicStyle(st)
    form.textAlign = st.textAlign ?? TextAlignType.Left
    form.letterSpacing =
      typeof st.letterSpacing === 'number' && !Number.isNaN(st.letterSpacing) ? st.letterSpacing : 0
  }
}

function normalizeColor(v: unknown, fallback: string): string {
  if (typeof v === 'string' && v.length > 0) {
    return v
  }
  return fallback
}

function buildPatch(): IStyle {
  const lineDash = form.lineType === 'dashed' ? [5, 3] : []
  const base: IStyle = {
    strokeStyle: form.strokeStyle,
    fillStyle: form.fillStyle,
    lineWidth: form.lineWidth,
    globalAlpha: form.globalAlpha,
    lineDash,
  }
  if (!isTextSelected.value) {
    return base
  }
  return {
    ...base,
    fontFamily: form.fontFamily,
    fontSize: form.fontSize,
    fontWeight: form.bold ? FontWeightType.Bold : FontWeightType.Normal,
    fontStyle: form.italic ? FontStyleType.Italic : FontStyleType.Normal,
    textAlign: form.textAlign,
    letterSpacing: form.letterSpacing,
  }
}

function selectionStyleSignature(el: IElement): string {
  const st = el.style ?? {}
  const common = {
    id: el.id,
    type: el.type,
    strokeStyle: st.strokeStyle,
    fillStyle: st.fillStyle,
    lineWidth: st.lineWidth,
    globalAlpha: st.globalAlpha,
    lineDash: st.lineDash,
    fontFamily: st.fontFamily,
    fontSize: st.fontSize,
    fontWeight: st.fontWeight,
    fontStyle: st.fontStyle,
    textAlign: st.textAlign,
    letterSpacing: st.letterSpacing,
  }
  return JSON.stringify(common)
}

let lastSig = ''

function syncFromStage(): void {
  const sel = stage?.selected
  if (!sel) {
    lastSig = ''
    return
  }
  const sig = selectionStyleSignature(sel)
  if (applying.value) {
    lastSig = sig
    return
  }
  if (sig === lastSig) {
    return
  }
  lastSig = sig
  pullFromElement(sel)
}

/** 与 Text 构造/变换中宽度算法一致，避免仅改字号时包围盒不准 */
function syncTextLayout(t: Text): void {
  const fs = t.style.fontSize ?? 30
  t.height = fs * 1.1
  const font = `${t.style.fontStyle ?? 'normal'} ${t.style.fontWeight ?? 'normal'} ${fs}px ${t.style.fontFamily ?? 'sans-serif'}`
  const prev = Global.ctx.font
  Global.ctx.font = font.trim()
  t.width = Global.ctx.measureText(t.text).width * (fs / 10)
  Global.ctx.font = prev
  const { x, y } = t.coorPoint
  t.leftTop = { x: Math.min(x, x + t.width), y: Math.min(y, y + t.height) }
  t.rightBottom = { x: Math.max(x, x + t.width), y: Math.max(y, y + t.height) }
  t.updateDrawData()
}

function applyToSelection(): void {
  const sel = stage?.selected
  if (!sel) {
    return
  }
  applying.value = true
  try {
    stage?.beginChange()
    sel.updateStyle(buildPatch())
    if (sel.type === ElementType.Text) {
      syncTextLayout(sel as Text)
    }
    stage?.endChange(MementoTitle.UpdateStyle)
    lastSig = selectionStyleSignature(sel)
  } finally {
    applying.value = false
  }
}

function toggleBold(): void {
  if (!isTextSelected.value) {
    return
  }
  form.bold = !form.bold
  applyToSelection()
}

function toggleItalic(): void {
  if (!isTextSelected.value) {
    return
  }
  form.italic = !form.italic
  applyToSelection()
}

let pollTimer: ReturnType<typeof setInterval> | null = null
let rafId = 0

function selectionLoop(): void {
  const sel = stage?.selected
  showPanel.value = !!sel
  isTextSelected.value = sel?.type === ElementType.Text
  rafId = requestAnimationFrame(selectionLoop)
}

onMounted(() => {
  syncFromStage()
  pollTimer = setInterval(syncFromStage, 200)
  rafId = requestAnimationFrame(selectionLoop)
})

onUnmounted(() => {
  if (pollTimer) {
    clearInterval(pollTimer)
  }
  cancelAnimationFrame(rafId)
})
</script>

<style scoped>
/*
 * 与 LeftTopBar 同顶边 top:15px；在「绘图侧栏右缘」与「右侧图层面板」之间的条带内水平居中。
 */
.selection-toolbar {
  --sidebar-track: calc(200px + 36px);
  --sidebar-gap: 12px;
  --layer-reserve: calc(220px + 36px + 16px);
  --band-left: calc(var(--sidebar-track) + var(--sidebar-gap));
  --band-right: var(--layer-reserve);

  position: fixed;
  top: 15px;
  left: calc((var(--band-left) + 100vw - var(--band-right)) / 2);
  transform: translateX(-50%);
  z-index: 1002;
  box-sizing: border-box;
  width: fit-content;
  max-width: min(720px, calc(100vw - var(--band-left) - var(--band-right)));
  padding: 6px 12px;
  background: var(--editor-glass-bg);
  border: 1px solid var(--editor-glass-border-outer);
  border-radius: 8px;
  box-shadow: var(--editor-glass-shadow);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
}

.toolbar-inner {
  display: flex;
  align-items: center;
  justify-content: flex-start;
  flex-wrap: wrap;
  gap: 8px 12px;
  max-width: 100%;
}

.toolbar-group {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.toolbar-group.disabled {
  opacity: 0.45;
  pointer-events: none;
}

.divider-v {
  width: 1px;
  height: 26px;
  flex-shrink: 0;
  background: linear-gradient(
    180deg,
    rgba(200, 210, 230, 0.15) 0%,
    rgba(130, 150, 190, 0.45) 50%,
    rgba(200, 210, 230, 0.15) 100%
  );
  box-shadow: 1px 0 0 rgba(255, 255, 255, 0.65);
}

.unit-suffix {
  font-size: 12px;
  color: var(--editor-glass-text-muted);
  margin-left: -4px;
  user-select: none;
}

.unit-suffix.muted {
  color: #9ca3af;
}

/* 浅色毛玻璃上的 Element Plus 控件 */
.selection-toolbar :deep(.el-input__wrapper),
.selection-toolbar :deep(.el-select .el-input__wrapper) {
  background-color: rgba(255, 255, 255, 0.68);
  box-shadow: 0 0 0 1px rgba(200, 210, 230, 0.65) inset;
}

.selection-toolbar :deep(.el-input__wrapper:hover),
.selection-toolbar :deep(.el-select .el-input__wrapper:hover) {
  box-shadow: 0 0 0 1px rgba(37, 99, 235, 0.28) inset;
}

.selection-toolbar :deep(.el-input__inner),
.selection-toolbar :deep(.el-select__selected-item),
.selection-toolbar :deep(.el-select .el-input__inner) {
  color: var(--editor-glass-text);
}

.selection-toolbar :deep(.el-input-number__decrease),
.selection-toolbar :deep(.el-input-number__increase) {
  background: rgba(255, 255, 255, 0.55);
  color: var(--editor-glass-text-muted);
  border-color: rgba(200, 210, 230, 0.8);
}

.selection-toolbar :deep(.el-input-number__decrease:hover),
.selection-toolbar :deep(.el-input-number__increase:hover) {
  color: var(--editor-glass-accent);
}

.selection-toolbar :deep(.el-slider__runway) {
  background-color: rgba(55, 75, 120, 0.12);
}

.selection-toolbar :deep(.el-slider__bar) {
  background: linear-gradient(90deg, #3b6fc8, #5b8def);
}

.selection-toolbar :deep(.el-slider__button) {
  border-color: rgba(200, 210, 230, 0.95);
}

.selection-toolbar :deep(.fmt-btns .el-button) {
  background: rgba(255, 255, 255, 0.6);
  border-color: rgba(200, 210, 230, 0.85);
  color: var(--editor-glass-text);
}

.selection-toolbar :deep(.fmt-btns .el-button:hover) {
  background: #eff6ff;
  border-color: rgba(37, 99, 235, 0.35);
  color: var(--editor-glass-accent);
}

.selection-toolbar :deep(.fmt-btns .el-button--primary) {
  background: #2563eb;
  border-color: #1d4ed8;
  color: #fff;
}

.ctl-font-family {
  width: 130px;
}

.ctl-font-size {
  width: 100px;
}

.ctl-letter {
  width: 88px;
}

.ctl-align {
  width: 96px;
}

.ctl-line-width {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  width: 132px;
}

.ctl-line-width :deep(.el-slider) {
  flex: 1;
  min-width: 0;
}

.line-width-value {
  flex-shrink: 0;
  min-width: 18px;
  font-size: 11px;
  color: var(--editor-glass-text-muted);
  text-align: right;
}

.ctl-line-type {
  width: 88px;
}

.fmt-btns :deep(.el-button) {
  min-width: 32px;
  padding: 5px 10px;
  font-weight: 700;
}

.color-ctl {
  display: inline-flex;
  align-items: center;
  vertical-align: middle;
}

.ctl-alpha {
  width: 100px;
}

.toolbar-group :deep(.el-color-picker) {
  vertical-align: middle;
}
</style>
