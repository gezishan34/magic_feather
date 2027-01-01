<template>
  <div class="layer-panel-wrap">
    <div class="layer-rail">
      <IconButton
        :icon="open ? IconId.ChevronRight : IconId.ChevronLeft"
        :label="open ? '收起图层栏' : '拉出图层栏'"
        placement="left"
        @click="toggle"
      />
    </div>

    <aside
      class="layer-panel"
      :class="{ collapsed: !open }"
      role="complementary"
      aria-label="图层管理"
    >
      <div class="layer-panel-inner">
        <h3 class="title">图层管理</h3>
        <div class="layer-list" v-if="rows.length">
          <div
            v-for="row in rows"
            :key="row.id"
            class="layer-row"
            :class="{ selected: row.id === selectedId }"
            :style="{ paddingLeft: `${12 + row.depth * 14}px` }"
            draggable="true"
            @dragstart="onDragStart($event, row)"
            @dragend="onDragEnd"
            @dragover.prevent="onDragOver"
            @drop="onDrop($event, row)"
            @click="onRowClick(row)"
          >
            <button
              v-if="row.isContainer"
              type="button"
              class="expand-btn"
              :class="{ expanded: expanded[row.id] }"
              :aria-expanded="!!expanded[row.id]"
              aria-label="展开或折叠组合"
              @click.stop="toggleExpand(row.id)"
            >
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="9 18 15 12 9 6"></polyline>
              </svg>
            </button>
            <span v-else class="expand-placeholder"></span>
            <span class="layer-icon" :title="row.label">
              <svg class="tool-icon" aria-hidden="true">
                <use :xlink:href="spriteIconHref(getIconForType(row.elementType))"></use>
              </svg>
            </span>
            <span class="layer-label" :title="row.id">{{ row.label }}</span>
          </div>
        </div>
        <div v-else class="layer-empty">暂无图元</div>
      </div>
    </aside>
  </div>
</template>

<script setup lang="ts">
import type { IContainer, IElement, Stage } from '@/rainbow'
import { ElementType, stage } from '@/rainbow'
import { onMounted, onUnmounted, ref, computed } from 'vue'
import { IconId, type SpriteIconId, spriteIconHref } from '@/icons/registry'
import IconButton from '@/components/common/IconButton.vue'
import { useEditorLayout } from '@/composables/useEditorLayout'

// 单行元素
interface LayerRow {
  id: string // 元素 ID
  depth: number // 缩进层级（用于视觉树形结构）
  label: string // 行内显示文本
  elementType: ElementType // 图元类型（用于图标映射）
  isContainer: boolean // 是否为容器（组合）
  parentId: string | null // 所属父容器 ID；顶层为 null
}

// 图元类型 -> 中文名称
const TYPE_LABELS: Partial<Record<ElementType, string>> = {
  [ElementType.Container]: '组合',
  [ElementType.Graphics]: '图形',
  [ElementType.Rect]: '矩形',
  [ElementType.RoundHeadRect]: '圆头矩形',
  [ElementType.RoundRect]: '圆角矩形',
  [ElementType.Rhomboid]: '平行四边形',
  [ElementType.Rhombic]: '菱形',
  [ElementType.Elipse]: '椭圆',
  [ElementType.Triangle]: '三角形',
  [ElementType.IsoscelesTriangle]: '等腰三角形',
  [ElementType.EquilateralTriangle]: '等边三角形',
  [ElementType.Pentagon]: '五边形',
  [ElementType.RegularPentagon]: '正五边形',
  [ElementType.Hexagon]: '六边形',
  [ElementType.RegularHexagon]: '正六边形',
  [ElementType.Heptagon]: '七边形',
  [ElementType.RegularHeptagon]: '正七边形',
  [ElementType.Octagon]: '八边形',
  [ElementType.RegularOctagon]: '正八边形',
  [ElementType.IsoscelesTrapezoid]: '等腰梯形',
  [ElementType.RightTrapezoid]: '直角梯形',
  [ElementType.FreePath]: '自由路径',
  [ElementType.Line]: '直线',
  [ElementType.Arrow]: '箭头',
  [ElementType.Text]: '文本',
}

// 图元类型 -> 图标
const TYPE_ICONS: Partial<Record<ElementType, SpriteIconId>> = {
  [ElementType.Container]: IconId.Tool,
  [ElementType.Graphics]: IconId.Tool,
  [ElementType.Rect]: IconId.Rect,
  [ElementType.RoundHeadRect]: IconId.RoundHeadRect,
  [ElementType.RoundRect]: IconId.RoundRect,
  [ElementType.Rhomboid]: IconId.Rhombic,
  [ElementType.Rhombic]: IconId.Rhombic,
  [ElementType.Elipse]: IconId.Ellipse,
  [ElementType.Triangle]: IconId.Triangle,
  [ElementType.IsoscelesTriangle]: IconId.IsoscelesTriangle,
  [ElementType.EquilateralTriangle]: IconId.EquilateralTriangle,
  [ElementType.Pentagon]: IconId.Pentagon,
  [ElementType.RegularPentagon]: IconId.RegularPentagon,
  [ElementType.Hexagon]: IconId.Hexagon,
  [ElementType.RegularHexagon]: IconId.RegularHexagon,
  [ElementType.Heptagon]: IconId.Heptagon,
  [ElementType.RegularHeptagon]: IconId.RegularHeptagon,
  [ElementType.Octagon]: IconId.Octagon,
  [ElementType.RegularOctagon]: IconId.RegularOctagon,
  [ElementType.IsoscelesTrapezoid]: IconId.IsoscelesTrapezoid,
  [ElementType.RightTrapezoid]: IconId.RightTrapezoid,
  [ElementType.FreePath]: IconId.Pen,
  [ElementType.Line]: IconId.Line,
  [ElementType.Arrow]: IconId.Arrow,
  [ElementType.Text]: IconId.Text,
}

// 获取图元对应图标
function getIconForType(type: ElementType): SpriteIconId {
  return TYPE_ICONS[type] ?? IconId.Tool
}

// 获取图元显示名称
function getElementLabel(el: IElement): string {
  return TYPE_LABELS[el.type] ?? el.type
}

// 右侧图层面板开关
const { layerPanelOpen: open } = useEditorLayout()
// 记录容器是否展开，<id,是否展开>
const expanded = ref<Record<string, boolean>>({})
// 图层列表
const rows = ref<LayerRow[]>([])
// 当前选中的图元 id
const selectedId = computed(() => stage?.selected?.id ?? '')

// 定时轮询句柄：周期性将 stage 状态同步到面板
let pollTimer: ReturnType<typeof setInterval> | null = null
// 上一次状态签名：用于快速判断是否需要刷新 rows，减少无效重渲染
let lastSig = ''

// 拖拽中的源项信息（只允许同级重排）
type DragPayload = { parentId: string | null; id: string }
// 当前拖拽缓存；dragstart 写入，drop/dragend 清空
let dragPayload: DragPayload | null = null

// 根据 id 在顶层图元及组合容器子图元中递归查找图元
function findElementById(id: string): IElement | undefined {
  const st = stage
  if (!st) return undefined
  const dfs = (el: IElement): IElement | undefined => {
    if (el.id === id) return el
    if ('children' in el) {
      for (const child of (el as IContainer).children) {
        const found = dfs(child)
        if (found) return found
      }
    }
    return undefined
  }
  for (const topId of st.elementOrder) {
    const top = st.elementMap.get(topId)
    if (!top) continue
    const found = dfs(top)
    if (found) return found
  }
  return undefined
}

// 从 stage 构建面板所需的图层数据
function buildRows(): LayerRow[] {
  const st = stage
  if (!st) return []
  const editor: Stage = st
  const out: LayerRow[] = []
  // stage 内部通常是底层在前，面板展示需要顶层在前，因此 reverse
  const topFirst = [...editor.elementOrder].reverse()

  // 深度优先展开树结构：容器展开时递归收集子元素
  // 注意：容器子图元不在 elementMap 中，必须从父容器的 children 递归获取
  function walk(el: IElement, depth: number, parentId: string | null) {
    const isContainer = el.type === ElementType.Container
    out.push({
      id: el.id,
      depth,
      label: getElementLabel(el),
      elementType: el.type,
      isContainer,
      parentId,
    })
    if (isContainer && expanded.value[el.id]) {
      const children = (el as IContainer).children ?? []
      const childTopFirst = [...children].reverse()
      for (const c of childTopFirst) {
        if (c) walk(c, depth + 1, el.id)
      }
    }
  }

  for (const id of topFirst) {
    const el = editor.elementMap.get(id)
    if (el) walk(el, 0, null)
  }
  return out
}

/**
 * 将 stage 的数据同步到 rows
 */
function syncFromStage() {
  const next = buildRows()
  // 签名包含：完整可见树结构（id/父级/层级/类型）+ 展开状态 + 当前选中项
  // 这样任何层级的子图元变化（新增/删除/组合/取消组合/撤销恢复）都能及时刷新
  const sig =
    next.map(row => `${row.id}>${row.parentId}>${row.depth}>${row.elementType}`).join('|') +
    '|' +
    JSON.stringify(expanded.value) +
    '|' +
    (stage?.selected?.id ?? '')
  if (sig !== lastSig || next.length !== rows.value.length) {
    lastSig = sig
    rows.value = next
  }
}

// 切换指定容器的展开/折叠状态，并立即刷新面板数据
function toggleExpand(id: string) {
  expanded.value = { ...expanded.value, [id]: !expanded.value[id] }
  syncFromStage()
}

// 打开/收起整个右侧图层面板
function toggle() {
  open.value = !open.value
}

// 点击图层行：将对应图元设为当前选中
function onRowClick(row: LayerRow) {
  const el = findElementById(row.id)
  if (el) stage?.cutSelect(el)
}

// 获取同级元素列表（返回“顶层优先”顺序，便于拖拽计算插入位置）
function siblingsTopFirst(parentId: string | null): string[] {
  const s = stage
  if (!s) return []
  if (parentId === null) {
    return [...s.elementOrder].reverse()
  }
  const p = findElementById(parentId) as IContainer | undefined
  if (!p?.children) return []
  return [...p.children].reverse().map((c) => c.id)
}

// 应用同级重排结果到 stage（内部接口需要“底层优先”顺序）
function applySiblingOrder(parentId: string | null, topFirstIds: string[]) {
  const bottomFirst = [...topFirstIds].reverse()
  if (parentId === null) {
    stage?.setRootElementOrder(bottomFirst)
  } else {
    stage?.setContainerChildrenOrder(parentId, bottomFirst)
  }
  syncFromStage()
}

// 开始拖拽：记录源元素与其父容器
function onDragStart(_e: DragEvent, row: LayerRow) {
  dragPayload = { parentId: row.parentId, id: row.id }
}

// 结束拖拽：清理缓存，防止后续误用旧数据
function onDragEnd() {
  dragPayload = null
}

// 拖拽经过：显式标记为 move 语义
function onDragOver(e: DragEvent) {
  e.dataTransfer!.dropEffect = 'move'
}

// 执行拖拽放置：仅允许同级重排，不允许跨层级移动
function onDrop(e: DragEvent, targetRow: LayerRow) {
  e.preventDefault()
  const src = dragPayload
  if (!src || !stage) return
  if (src.parentId !== targetRow.parentId) return
  if (src.id === targetRow.id) return

  const list = siblingsTopFirst(src.parentId)
  const from = list.indexOf(src.id)
  const targetId = targetRow.id
  const rest = list.filter((_, i) => i !== from)
  const insertAt = rest.indexOf(targetId)
  if (from === -1 || insertAt === -1) return
  const item = list[from]
  if (item === undefined) return
  rest.splice(insertAt, 0, item)
  applySiblingOrder(src.parentId, rest)
  dragPayload = null
}

// 组件挂载后先同步一次，再开启轮询同步（兼容 stage 非响应式数据结构）
onMounted(() => {
  syncFromStage()
  pollTimer = setInterval(syncFromStage, 280)
})

// 组件卸载时销毁轮询，避免内存泄漏和重复同步
onUnmounted(() => {
  if (pollTimer) clearInterval(pollTimer)
})
</script>

<style scoped>
.layer-panel-wrap {
  position: fixed;
  top: var(--editor-top-offset);
  right: 0;
  height: calc(100vh - var(--editor-top-offset));
  z-index: 1000;
  display: flex;
  flex-direction: row-reverse;
  align-items: stretch;
  transition: top 0.25s ease, height 0.25s ease;
}

.layer-rail {
  width: 36px;
  flex-shrink: 0;
  box-sizing: border-box;
  padding: 8px 0 48px;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: var(--editor-glass-bg-soft);
  border-left: 1px solid var(--editor-glass-border-outer);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
  box-shadow: var(--editor-glass-shadow-toggle);
}

.layer-panel {
  width: 220px;
  overflow: hidden;
  transition: width 0.25s ease;
  box-sizing: border-box;
}

.layer-panel.collapsed {
  width: 0;
}

.layer-panel-inner {
  width: 220px;
  height: 100%;
  padding: 12px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  background: var(--editor-glass-bg);
  border-left: 1px solid var(--editor-glass-border-outer);
  border-radius: 8px 0 0 8px;
  overflow: hidden;
  backdrop-filter: var(--editor-glass-blur);
  -webkit-backdrop-filter: var(--editor-glass-blur);
  box-shadow: var(--editor-glass-shadow);
}

.title {
  margin: 0 0 12px 0;
  font-size: 14px;
  color: var(--editor-glass-text);
  font-weight: 600;
  flex-shrink: 0;
}

.layer-list {
  flex: 1;
  min-height: 0;
  min-width: 0;
  overflow: auto;
  margin: 0 -4px;
  padding: 0 4px 4px;
  scrollbar-width: thin;
  scrollbar-color: rgba(37, 99, 235, 0.35) rgba(255, 255, 255, 0.35);
}

.layer-list::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

.layer-list::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.35);
  border-radius: 4px;
}

.layer-list::-webkit-scrollbar-thumb {
  background: rgba(37, 99, 235, 0.35);
  border-radius: 4px;
  min-width: 24px;
  min-height: 24px;
}

.layer-list::-webkit-scrollbar-thumb:hover {
  background: rgba(37, 99, 235, 0.55);
}

.layer-list::-webkit-scrollbar-corner {
  background: transparent;
}

.layer-empty {
  font-size: 13px;
  color: var(--editor-glass-text-muted);
  padding: 8px 4px;
}

.layer-row {
  display: flex;
  align-items: center;
  gap: 4px;
  width: max-content;
  min-width: 100%;
  box-sizing: border-box;
  padding: 8px 8px;
  margin-bottom: 4px;
  border-radius: 8px;
  cursor: pointer;
  user-select: none;
  font-size: 12px;
  color: var(--editor-glass-text);
  border: 1px solid transparent;
  transition: background-color 0.15s ease, box-shadow 0.15s ease;
}

.layer-row:hover {
  background: rgba(237, 242, 255, 0.95);
  box-shadow: 0 1px 6px rgba(55, 85, 150, 0.08);
}

.layer-row.selected {
  background: #dbeafe;
  border-color: #2563eb;
  color: #1e3a8a;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.75);
}

.expand-btn {
  flex-shrink: 0;
  width: 22px;
  height: 22px;
  padding: 0;
  border: none;
  background: transparent;
  color: var(--editor-glass-text-muted);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
  transition: transform 0.2s ease, background-color 0.15s ease;
}

.expand-btn:hover {
  background: rgba(37, 99, 235, 0.12);
  color: var(--editor-glass-accent);
}

.expand-btn.expanded {
  transform: rotate(90deg);
}

.expand-placeholder {
  width: 22px;
  flex-shrink: 0;
}

.layer-label {
  flex: 0 0 auto;
  white-space: nowrap;
  padding-right: 8px;
}

.layer-icon {
  width: 16px;
  height: 16px;
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.tool-icon {
  width: 100%;
  height: 100%;
  fill: currentColor;
}
</style>
