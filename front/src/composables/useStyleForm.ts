import { onUnmounted, reactive, ref } from 'vue'
import type { IElement, IStyle } from '@/rainbow'
import { ElementType, Global, MementoTitle, Text, mouseContext, stage } from '@/rainbow'
import { FontStyleType, FontWeightType, TextAlignType } from '@/rainbow/dist/enum/style.js'

type LineTypeUi = 'solid' | 'dashed'

export interface StyleFormState {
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

const form = reactive<StyleFormState>({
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

const isTextSelected = ref(false)

let applying = false
let lastSig = ''
let users = 0
let pollTimer: ReturnType<typeof setInterval> | null = null

function lineDashToLineType(dash?: number[]): LineTypeUi {
  return dash && dash.length > 0 ? 'dashed' : 'solid'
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

function normalizeColor(v: unknown, fallback: string): string {
  return typeof v === 'string' && v.length > 0 ? v : fallback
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
    form.fontFamily =
      typeof st.fontFamily === 'string' && st.fontFamily ? st.fontFamily : '"Microsoft YaHei", sans-serif'
    form.fontSize = typeof st.fontSize === 'number' && st.fontSize > 0 ? st.fontSize : 16
    form.bold = isBoldStyle(st)
    form.italic = isItalicStyle(st)
    form.textAlign = st.textAlign ?? TextAlignType.Left
    form.letterSpacing =
      typeof st.letterSpacing === 'number' && !Number.isNaN(st.letterSpacing) ? st.letterSpacing : 0
  }
}

function buildBaseStyle(): IStyle {
  return {
    strokeStyle: form.strokeStyle,
    fillStyle: form.fillStyle,
    lineWidth: form.lineWidth,
    globalAlpha: form.globalAlpha,
    lineDash: form.lineType === 'dashed' ? [5, 3] : [],
  }
}

function buildPatch(): IStyle {
  const base = buildBaseStyle()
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
  return JSON.stringify({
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
  })
}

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

function applySelected(): void {
  const sel = stage?.selected
  if (!sel) {
    return
  }
  applying = true
  try {
    stage?.beginChange()
    sel.updateStyle(buildPatch())
    if (sel.type === ElementType.Text) {
      syncTextLayout(sel as Text)
    }
    stage?.endChange(MementoTitle.UpdateStyle)
    lastSig = selectionStyleSignature(sel)
  } finally {
    applying = false
  }
}

/** 修改样式（颜色/线宽/线型/透明度）：作用到选中图元，同时更新默认绘制样式 */
function applyShapeStyle(): void {
  mouseContext.setStyle(buildBaseStyle())
  applySelected()
}

/** 修改文字样式：作用到选中的文本图元，同时更新默认文字样式 */
function applyTextStyleAndDefault(): void {
  const base = buildBaseStyle()
  mouseContext.setStyle({
    ...base,
    fontFamily: form.fontFamily,
    fontSize: form.fontSize,
    fontWeight: form.bold ? FontWeightType.Bold : FontWeightType.Normal,
    fontStyle: form.italic ? FontStyleType.Italic : FontStyleType.Normal,
    textAlign: form.textAlign,
    letterSpacing: form.letterSpacing,
  })
  applySelected()
}

function toggleBold(): void {
  if (!isTextSelected.value) return
  form.bold = !form.bold
  applyTextStyleAndDefault()
}

function toggleItalic(): void {
  if (!isTextSelected.value) return
  form.italic = !form.italic
  applyTextStyleAndDefault()
}

function setTextAlign(align: TextAlignType): void {
  if (!isTextSelected.value) return
  form.textAlign = align
  applyTextStyleAndDefault()
}

function syncFromStage(): void {
  const sel = stage?.selected
  isTextSelected.value = sel?.type === ElementType.Text
  if (!sel) {
    lastSig = ''
    return
  }
  const sig = selectionStyleSignature(sel)
  if (applying) {
    lastSig = sig
    return
  }
  if (sig === lastSig) {
    return
  }
  lastSig = sig
  pullFromElement(sel)
}

function acquire(): void {
  users += 1
  if (users === 1) {
    syncFromStage()
    pollTimer = setInterval(syncFromStage, 200)
  }
}

function release(): void {
  users = Math.max(0, users - 1)
  if (users === 0 && pollTimer) {
    clearInterval(pollTimer)
    pollTimer = null
  }
}

export function useStyleForm() {
  acquire()
  onUnmounted(release)

  return {
    form,
    isTextSelected,
    applyShapeStyle,
    applyTextStyle: applyTextStyleAndDefault,
    toggleBold,
    toggleItalic,
    setTextAlign,
  }
}
