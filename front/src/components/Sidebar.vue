<template>
  <div class="sidebar-container">
    <div class="sidebar-rail">
      <IconButton
        :icon="open ? IconId.ChevronLeft : IconId.ChevronRight"
        :label="open ? '收起图形栏' : '拉出图形栏'"
        placement="right"
        @click="toggle"
      />
    </div>

    <aside class="sidebar-detail" :class="{ collapsed: !open }" role="complementary">
      <div class="sidebar-detail-inner">
        <h3 class="title">绘图工具</h3>
        <div class="icon-menu">
          <el-tooltip
            v-for="item in items"
            :key="item.value"
            :content="item.label"
            placement="right"
            :show-after="250"
          >
            <button
              type="button"
              class="icon-menu-item"
              :class="{ active: item.value === selected }"
              :aria-label="item.label"
              @click="select(item.value)"
            >
              <svg class="tool-icon" aria-hidden="true">
                <use :xlink:href="spriteIconHref(item.iconId)"></use>
              </svg>
            </button>
          </el-tooltip>
        </div>
      </div>
    </aside>
  </div>
</template>

<script setup lang="ts">
import { IconId, type SpriteIconId, spriteIconHref } from '@/icons/registry'
import IconButton from '@/components/common/IconButton.vue'
import { MouseDrawType } from '@/rainbow'
import { useDrawTool } from '@/composables/useDrawTool'
import { useEditorLayout } from '@/composables/useEditorLayout'

const items: { label: string; value: number; iconId: SpriteIconId }[] = [
  { label: '矩形', value: MouseDrawType.Rect, iconId: IconId.Rect },
  { label: '正方形', value: MouseDrawType.Square, iconId: IconId.Square },
  { label: '菱形', value: MouseDrawType.Rhombic, iconId: IconId.Rhombic },
  { label: '圆形', value: MouseDrawType.Circle, iconId: IconId.Circle },
  { label: '椭圆', value: MouseDrawType.Elipse, iconId: IconId.Ellipse },
  { label: '圆角矩形', value: MouseDrawType.RoundRect, iconId: IconId.RoundRect },
  { label: '圆头矩形', value: MouseDrawType.RoundHeadRect, iconId: IconId.RoundHeadRect },
  { label: '直线', value: MouseDrawType.Line, iconId: IconId.Line },
  { label: '箭头', value: MouseDrawType.Arrow, iconId: IconId.Arrow },
  { label: '三角形', value: MouseDrawType.Triangle, iconId: IconId.Triangle },
  { label: '等腰三角形', value: MouseDrawType.IsoscelesTriangle, iconId: IconId.IsoscelesTriangle },
  { label: '等边三角形', value: MouseDrawType.EquilateralTriangle, iconId: IconId.EquilateralTriangle },
  { label: '五边形', value: MouseDrawType.Pentagon, iconId: IconId.Pentagon },
  { label: '正五边形', value: MouseDrawType.RegularPentagon, iconId: IconId.RegularPentagon },
  { label: '六边形', value: MouseDrawType.Hexagon, iconId: IconId.Hexagon },
  { label: '正六边形', value: MouseDrawType.RegularHexagon, iconId: IconId.RegularHexagon },
  { label: '七边形', value: MouseDrawType.Heptagon, iconId: IconId.Heptagon },
  { label: '正七边形', value: MouseDrawType.RegularHeptagon, iconId: IconId.RegularHeptagon },
  { label: '八边形', value: MouseDrawType.Octagon, iconId: IconId.Octagon },
  { label: '正八边形', value: MouseDrawType.RegularOctagon, iconId: IconId.RegularOctagon },
  { label: '等腰梯形', value: MouseDrawType.IsoscelesTrapezoid, iconId: IconId.IsoscelesTrapezoid },
  { label: '直角梯形', value: MouseDrawType.RightTrapezoid, iconId: IconId.RightTrapezoid },
]

const { selected, select } = useDrawTool()
const { sidebarOpen: open } = useEditorLayout()

function toggle() {
  open.value = !open.value
}
</script>

<style scoped>
.sidebar-container {
  position: fixed;
  top: var(--editor-top-offset);
  left: 0;
  height: calc(100vh - var(--editor-top-offset));
  z-index: 1000;
  display: flex;
  align-items: stretch;
  transition: top 0.25s ease, height 0.25s ease;
}

.sidebar-rail {
  width: 36px;
  flex-shrink: 0;
  box-sizing: border-box;
  padding-top: 8px;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: var(--editor-glass-bg-soft);
  border-right: 1px solid var(--editor-glass-border-outer);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
  box-shadow: var(--editor-glass-shadow-toggle);
}

.sidebar-detail {
  width: 200px;
  overflow: hidden;
  transition: width 0.25s ease;
  box-sizing: border-box;
}

.sidebar-detail.collapsed {
  width: 0;
}

.sidebar-detail-inner {
  width: 200px;
  height: 100%;
  padding: 12px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  background: var(--editor-glass-bg);
  border-right: 1px solid var(--editor-glass-border-outer);
  border-radius: 0 8px 8px 0;
  backdrop-filter: var(--editor-glass-blur);
  -webkit-backdrop-filter: var(--editor-glass-blur);
  box-shadow: var(--editor-glass-shadow);
}

.title {
  margin: 0 0 12px 0;
  font-size: 14px;
  color: var(--editor-glass-text);
  font-weight: 600;
}

.icon-menu {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 6px;
}

.icon-menu-item {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 40px;
  padding: 0;
  border-radius: 8px;
  border: 1px solid transparent;
  background: transparent;
  color: var(--editor-glass-text);
  cursor: pointer;
  user-select: none;
  transition: all 0.2s ease;
  position: relative;
  box-sizing: border-box;
}

.icon-menu-item:hover {
  background: var(--editor-glass-chip-hover);
  border-color: rgba(37, 99, 235, 0.22);
  transform: translateY(-1px);
  box-shadow: 0 4px 16px rgba(55, 85, 150, 0.1);
  color: var(--editor-glass-accent);
}

.icon-menu-item.active {
  background: #2563eb;
  color: #fff;
  border-color: rgba(96, 165, 250, 0.65);
  box-shadow:
    0 2px 12px rgba(37, 99, 235, 0.28),
    inset 0 1px 0 rgba(255, 255, 255, 0.22);
}

.icon-menu-item.active:hover {
  background: #1d4ed8;
  color: #fff;
}

.tool-icon {
  width: 22px;
  height: 22px;
  fill: currentColor;
}
</style>
