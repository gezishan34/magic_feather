import { onUnmounted, ref } from 'vue'
import type { IStyle } from '@/rainbow'
import { MementoTitle, MouseContext, stage } from '@/rainbow'
import { ElMessage } from 'element-plus'

const active = ref(false)
let sourceId = ''
let copiedStyle: IStyle | null = null
let timer: ReturnType<typeof setInterval> | null = null

function restoreCursor(): void {
  const mc = MouseContext.create()
  mc.setMouseStyleType(mc.getMouseStyleType())
}

function clearTimer(): void {
  if (timer) {
    clearInterval(timer)
    timer = null
  }
}

function cancel(): void {
  if (!active.value) return
  active.value = false
  clearTimer()
  restoreCursor()
}

function applyToSelected(): void {
  if (!active.value || !copiedStyle) return
  const sel = stage?.selected
  if (!sel || sel.id === sourceId) return
  try {
    stage?.beginChange()
    sel.updateStyle(JSON.parse(JSON.stringify(copiedStyle)) as IStyle)
    stage?.endChange(MementoTitle.UpdateStyle)
  } catch (err) {
    console.warn('格式刷应用样式失败：', err)
  }
  cancel()
}

function watchSelection(): void {
  clearTimer()
  timer = setInterval(applyToSelected, 120)
}

/** 格式刷：复制当前选中图元样式，点击下一个选中的图元后应用并退出 */
export function useFormatPainter() {
  function toggle(): void {
    if (active.value) {
      cancel()
      return
    }
    const sel = stage?.selected
    if (!sel) {
      ElMessage.warning('请先选中一个图元')
      return
    }
    sourceId = sel.id
    copiedStyle = JSON.parse(JSON.stringify(sel.style ?? {})) as IStyle
    active.value = true
    const canvas = document.getElementById('canvas')
    if (canvas) {
      canvas.style.cursor = 'copy'
    }
    watchSelection()
  }

  onUnmounted(cancel)

  return { active, toggle, cancel }
}
