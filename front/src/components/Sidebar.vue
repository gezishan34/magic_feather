<template>
  <div class="sidebar-container" :class="{ closed: !open }">
    <aside class="sidebar" role="complementary">
      <h3 class="title">绘图工具</h3>
      <!-- 改为网格布局的图标菜单 -->
      <div class="icon-menu">
        <div 
          v-for="item in items" 
          :key="item.value"
          class="icon-menu-item"
          :class="{ active: item.value === selected }"
          @click="select(item.value)"
        >
          <!-- SVG图标容器 -->
          <div class="icon-wrapper">
            <svg class="tool-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(item.iconId)"></use>
            </svg>
          </div>
          <!-- 工具名称 -->
          <span class="tool-label">{{ item.label }}</span>
        </div>
      </div>

      <div class="spacer"></div>
      <button class="btn" @click="clear()">清除画布</button>
    </aside>
    
    <button 
      class="toggle" 
      @click="toggle" 
      :aria-expanded="open"
    >
      <span v-if="open">«</span>
      <span v-else>»</span>
    </button>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { IconId, type SpriteIconId, spriteIconHref } from '@/icons/registry'
import { MouseContext, MouseDrawType, stage } from '../rainbow'

const items: { label: string; value: number; iconId: SpriteIconId }[] = [
  { label: '拖拽', value: MouseDrawType.Drag, iconId: IconId.Drag },
  { label: '选择', value: MouseDrawType.Select, iconId: IconId.Select },
  { label: '文本', value: MouseDrawType.Text, iconId: IconId.Text },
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
  { label: '画笔', value: MouseDrawType.FreePath, iconId: IconId.Pen },
]

const selected = ref<number>(MouseDrawType.Select)
const open = ref<boolean>(true)
const mouseContext = MouseContext.create()

function select(value: number) {
  selected.value = value
  mouseContext.setState(value)
}

function clear() {
  try {
    stage?.reset();
  }
  catch (e) {
    console.warn('无法通过 Sidebar 清除画布：', e)
  }
}

function toggle() {
  open.value = !open.value
}
</script>

<style scoped>
.sidebar-container {
  position: fixed;
  top: 15vh;
  left: 0;
  height: 70vh;
  z-index: 1000;
  display: flex;
  align-items: center;
  transition: transform 280ms ease;
}

.sidebar-container.closed {
  transform: translateX(-200px);
  pointer-events: none;
}

.sidebar-container .toggle {
  pointer-events: auto;
}

.sidebar-container.closed .toggle {
  pointer-events: auto;
}

.sidebar {
  width: 200px;
  padding: 12px;
  background: var(--editor-glass-bg);
  border-right: 1px solid var(--editor-glass-border-outer);
  display: flex;
  flex-direction: column;
  height: 100%;
  box-sizing: border-box;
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

/* 核心：网格布局样式 - 每行3个 */
.icon-menu {
  display: grid;
  /* 定义3列，每列宽度均分，列间距8px */
  grid-template-columns: repeat(3, 1fr);
  gap: 8px; /* 行列间距 */
  padding: 0;
  margin: 0;
}

/* 图标菜单项样式 */
.icon-menu-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 8px 4px;
  border-radius: 8px;
  border: 1px solid transparent;
  cursor: pointer;
  user-select: none;
  transition: all 0.2s ease;
  position: relative;
  min-height: 60px;
  color: var(--editor-glass-text);
}

/* 悬停：浅色描边 + 内层亮斑 */
.icon-menu-item:hover {
  background: var(--editor-glass-chip-hover);
  border: 1px solid rgba(37, 99, 235, 0.22);
  transform: translateY(-1px);
  box-shadow: 0 4px 16px rgba(55, 85, 150, 0.1);
}

/* 选中状态 */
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
}

/* 选中状态左侧边框 */
.icon-menu-item.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 3px;
  background: #60a5fa;
}

/* 图标容器 */
.icon-wrapper {
  width: 24px;
  height: 24px;
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* SVG图标样式 */
.tool-icon {
  width: 100%;
  height: 100%;
  fill: currentColor; /* 继承文字颜色，选中时会变成白色 */
}

/* 工具名称标签 */
.tool-label {
  font-size: 12px;
  text-align: center;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  width: 100%;
}

.spacer {
  flex: 1 1 auto;
}

.btn {
  padding: 10px 12px;
  border: none;
  background: #ef4444;
  color: #fff;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  transition: background-color 0.2s ease;
}

.btn:hover {
  background: #dc2626;
}

.toggle {
  width: 36px;
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--editor-glass-bg-soft);
  color: var(--editor-glass-text);
  border: 1px solid var(--editor-glass-border-outer);
  cursor: pointer;
  border-left: none;
  border-radius: 0 18px 18px 0;
  box-shadow: var(--editor-glass-shadow-toggle);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
  transition: background-color 0.2s ease, box-shadow 0.2s ease, color 0.2s ease;
}

.sidebar-container.closed .toggle {
  border-left: 1px solid var(--editor-glass-border-outer);
  border-right: none;
  border-radius: 0 18px 18px 0;
  box-shadow: var(--editor-glass-shadow-toggle);
}

.toggle:hover {
  background: var(--editor-glass-chip-hover);
  color: var(--editor-glass-accent);
  box-shadow:
    0 6px 18px rgba(55, 85, 150, 0.1),
    inset 0 1px 0 rgba(255, 255, 255, 0.9);
}

.toggle:active {
  background: rgba(255, 255, 255, 0.45);
}
</style>