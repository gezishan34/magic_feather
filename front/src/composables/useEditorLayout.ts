import { computed, ref } from 'vue'
import type { IUiInsets } from '@/rainbow'

/** 与 style.css / 各工具栏样式保持一致的布局尺寸 */
const EDITOR_HEADER_H = 44
const EDITOR_RIBBON_H = 98
const SIDEBAR_RAIL_W = 36
const SIDEBAR_DETAIL_W = 200
const LAYER_RAIL_W = 36
const LAYER_DETAIL_W = 220

/** 上侧详细菜单栏（Ribbon）展开状态，供顶部栏与左右侧栏共享 */
const ribbonOpen = ref(true)
/** 左侧图形选择栏详细面板展开状态 */
const sidebarOpen = ref(true)
/** 右侧图层树详细面板展开状态 */
const layerPanelOpen = ref(true)

/** 当前界面占位，用于把标尺/参考线对齐到可视画布区域 */
const uiInsets = computed<IUiInsets>(() => ({
  top: ribbonOpen.value ? EDITOR_HEADER_H + EDITOR_RIBBON_H : EDITOR_HEADER_H,
  left: sidebarOpen.value ? SIDEBAR_RAIL_W + SIDEBAR_DETAIL_W : SIDEBAR_RAIL_W,
  right: layerPanelOpen.value ? LAYER_RAIL_W + LAYER_DETAIL_W : LAYER_RAIL_W,
  bottom: 0,
}))

export function useEditorLayout() {
  function toggleRibbon() {
    ribbonOpen.value = !ribbonOpen.value
  }

  return { ribbonOpen, toggleRibbon, sidebarOpen, layerPanelOpen, uiInsets }
}
