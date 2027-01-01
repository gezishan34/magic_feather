<template>
  <div
    v-if="visible"
    class="context-menu-container"
    :style="{ top: `${top}px`, left: `${left}px` }"
    @click.self="closeMenu"
    @contextmenu.prevent
  >
    <div class="context-menu" :class="{ 'flyout-submenu-left': submenuFlyoutLeft }">
      <template v-for="(entry, index) in menuEntries" :key="index">
        <div
          v-if="entry.kind === 'action'"
          class="context-menu-item"
          @click="handleActionClick(entry)"
        >
          <span class="menu-item-label">{{ entry.label }}</span>
          <span v-if="entry.shortcut" class="menu-item-shortcut">{{ entry.shortcut }}</span>
        </div>

        <div v-else class="submenu-anchor">
          <div class="context-menu-item submenu-trigger">
            <span class="menu-item-label">{{ entry.label }}</span>
            <span class="submenu-chevron" aria-hidden="true">›</span>
          </div>
          <div class="submenu-flyout" role="menu">
            <div class="submenu-panel">
              <div
                v-for="(child, ci) in entry.children"
                :key="ci"
                class="context-menu-item submenu-item"
                :class="{ 'checkbox-item': !!child.checkboxKey }"
                :role="child.checkboxKey ? 'menuitemcheckbox' : 'menuitem'"
                :aria-checked="child.checkboxKey ? auxiliaryConfig[child.checkboxKey] : undefined"
                @click.stop="handleActionClick(child)"
              >
                <span
                  v-if="child.checkboxKey"
                  class="menu-item-checkbox"
                  :class="{ checked: auxiliaryConfig[child.checkboxKey] }"
                  aria-hidden="true"
                ></span>
                <span class="menu-item-label">{{ child.label }}</span>
                <span v-if="child.shortcut" class="menu-item-shortcut">{{ child.shortcut }}</span>
              </div>
            </div>
          </div>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup lang="ts">
import { stage, CommandId, type IAuxiliaryConfig } from '@/rainbow'
import { ref, reactive, onMounted, onUnmounted } from 'vue'
import { useEditorAuxiliary } from '@/composables/useEditorAuxiliary'

const visible = ref<boolean>(false)
const position = reactive({
  top: 0,
  left: 0,
})

interface MenuAction {
  label: string
  shortcut?: string
  action?: CommandId
  checkboxKey?: keyof IAuxiliaryConfig
}

const { auxiliaryConfig, toggleAuxiliary, syncFromStage } = useEditorAuxiliary()

type MenuEntry =
  | ({ kind: 'action' } & MenuAction)
  | { kind: 'submenu'; label: string; children: MenuAction[] }

const MENU_WIDTH = 200
const SUBMENU_WIDTH = 232
const ROW_HEIGHT = 40

const menuEntries: MenuEntry[] = [
  { kind: 'action', label: '复制', shortcut: 'Ctrl + C', action: CommandId.Copy },
  { kind: 'action', label: '剪切', shortcut: 'Ctrl + X', action: CommandId.Cut },
  { kind: 'action', label: '粘贴', shortcut: 'Ctrl + V', action: CommandId.Paste },
  { kind: 'action', label: '删除', shortcut: 'Backspace/Delete', action: CommandId.Delete },
  {
    kind: 'submenu',
    label: '层级',
    children: [
      { label: '置于顶层', shortcut: 'Ctrl + ]', action: CommandId.BringToFront },
      { label: '置于底层', shortcut: 'Ctrl + [', action: CommandId.SendToBack },
      { label: '上移一层', shortcut: 'Ctrl + Shift + ]', action: CommandId.BringForward },
      { label: '下移一层', shortcut: 'Ctrl + Shift + [', action: CommandId.SendBackward },
    ],
  },
  {
    kind: 'submenu',
    label: '对齐',
    children: [
      { label: '左对齐', shortcut: 'Alt + A', action: CommandId.AlignLeft },
      { label: '右对齐', shortcut: 'Alt + D', action: CommandId.AlignRight },
      { label: '顶部对齐', shortcut: 'Alt + W', action: CommandId.AlignTop },
      { label: '底部对齐', shortcut: 'Alt + S', action: CommandId.AlignBottom },
      { label: '水平居中对齐', shortcut: 'Alt + H', action: CommandId.AlignHCenter },
      { label: '垂直居中对齐', shortcut: 'Alt + V', action: CommandId.AlignVCenter },
    ],
  },
  {
    kind: 'submenu',
    label: '分布',
    children: [
      { label: '水平等距分布', shortcut: 'Ctrl + Alt + H', action: CommandId.DistributeH },
      { label: '垂直等距分布', shortcut: 'Ctrl + Alt + V', action: CommandId.DistributeV },
      { label: '上基线为基准垂直等距分布', action: CommandId.DistributeHTop },
      { label: '下基线为基准垂直等距分布', action: CommandId.DistributeHBottom },
      { label: '左基线为基准水平等距分布', action: CommandId.DistributeVLeft },
      { label: '右基线为基准水平等距分布', action: CommandId.DistributeVRight },
      { label: '中间线为基准垂直等距分布', action: CommandId.DistributeHCenter },
      { label: '中间线为基准水平等距分布', action: CommandId.DistributeVCenter },
    ],
  },
  {
    kind: 'submenu',
    label: '界面',
    children: [
      { label: '标尺', checkboxKey: 'showRulers' },
      { label: '网格线', checkboxKey: 'showGrid' },
      { label: '分页线', checkboxKey: 'showPageLines' },
      { label: '参考线', checkboxKey: 'showGuides' },
    ],
  },
]

const top = ref(0)
const left = ref(0)
/** 主菜单右侧空间不足时，二级菜单改向左展开 */
const submenuFlyoutLeft = ref(false)

function openMenu(e: MouseEvent) {
  e.preventDefault()
  syncFromStage()
  const viewportWidth = window.innerWidth
  const viewportHeight = window.innerHeight
  const menuHeight = menuEntries.length * ROW_HEIGHT

  let nx = e.clientX
  let ny = e.clientY

  if (nx + MENU_WIDTH > viewportWidth) {
    nx = e.clientX - MENU_WIDTH
  }
  if (ny + menuHeight > viewportHeight) {
    ny = e.clientY - menuHeight
  }

  submenuFlyoutLeft.value = nx + MENU_WIDTH + SUBMENU_WIDTH > viewportWidth

  position.left = nx
  position.top = ny
  top.value = position.top
  left.value = position.left
  visible.value = true
}

function closeMenu() {
  visible.value = false
}

function handleActionClick(item: MenuAction) {
  if (item.checkboxKey) {
    toggleAuxiliary(item.checkboxKey)
    return
  }
  closeMenu()
  if (!item.action) return
  try {
    const bus = stage?.commandController.bus
    bus?.dispatch(item.action)
  } catch (err) {
    console.warn('执行菜单动作出错：', err)
  }
}

function onEscape(e: KeyboardEvent) {
  if (e.key === 'Escape' && visible.value) {
    closeMenu()
  }
}

onMounted(() => {
  const canvas = document.getElementById('canvas')
  canvas?.addEventListener('contextmenu', openMenu)
  document.addEventListener('click', closeMenu)
  document.addEventListener('keydown', onEscape)
})

onUnmounted(() => {
  const canvas = document.getElementById('canvas')
  canvas?.removeEventListener('contextmenu', openMenu)
  document.removeEventListener('click', closeMenu)
  document.removeEventListener('keydown', onEscape)
})
</script>

<style scoped>
.context-menu-container {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  z-index: 3000;
  pointer-events: none;
}

.context-menu {
  position: absolute;
  width: 200px;
  background-color: #f7f7f8;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  border: 1px solid #e6e6e6;
  pointer-events: auto;
  overflow: visible;
}

.context-menu-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding: 10px 14px;
  font-size: 14px;
  color: #333;
  cursor: pointer;
  transition: background-color 0.15s ease, color 0.15s ease;
  border-bottom: 1px dashed #e6e6e6;
  user-select: none;
}

.context-menu > .context-menu-item:last-child,
.context-menu > .submenu-anchor:last-child .submenu-trigger {
  border-bottom: none;
}

.context-menu-item:hover {
  background-color: #eef2ff;
  color: #2563eb;
}

.menu-item-label {
  flex: 1;
  text-align: left;
  min-width: 0;
}

.menu-item-shortcut {
  flex-shrink: 0;
  font-size: 12px;
  color: #666;
  max-width: 118px;
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-family: ui-monospace, 'Cascadia Mono', 'Segoe UI Mono', monospace;
}

.context-menu-item:hover .menu-item-shortcut {
  color: #64748b;
}

.submenu-anchor {
  position: relative;
  border-bottom: 1px dashed #e6e6e6;
}

.submenu-anchor:last-child {
  border-bottom: none;
}

.submenu-trigger {
  border-bottom: none;
}

.submenu-chevron {
  flex-shrink: 0;
  font-size: 18px;
  line-height: 1;
  color: #94a3b8;
  margin-right: -2px;
  transform: translateY(-1px);
}

.submenu-trigger:hover .submenu-chevron {
  color: #2563eb;
}

.submenu-flyout {
  position: absolute;
  left: 100%;
  top: -1px;
  padding-left: 6px;
  margin-left: -6px;
  min-height: 100%;
  z-index: 2;
  visibility: hidden;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.12s ease, visibility 0.12s ease;
}

.context-menu.flyout-submenu-left .submenu-flyout {
  left: auto;
  right: 100%;
  padding-left: 0;
  padding-right: 6px;
  margin-left: 0;
  margin-right: -6px;
}

.submenu-anchor:hover .submenu-flyout {
  visibility: visible;
  opacity: 1;
  pointer-events: auto;
}

.submenu-panel {
  width: 232px;
  background-color: #f7f7f8;
  border-radius: 8px;
  box-shadow: 0 6px 24px rgba(15, 23, 42, 0.14);
  border: 1px solid #e2e8f0;
  overflow: hidden;
}

.submenu-item {
  border-bottom: 1px dashed #e6e6e6;
  font-size: 13px;
}

.submenu-item:last-child {
  border-bottom: none;
}

.submenu-item .menu-item-shortcut {
  max-width: 132px;
  font-size: 11px;
}

.menu-item-checkbox {
  flex-shrink: 0;
  width: 16px;
  height: 16px;
  border-radius: 4px;
  border: 1.5px solid #94a3b8;
  background-color: #ffffff;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  position: relative;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.menu-item-checkbox.checked {
  background-color: #2563eb;
  border-color: #2563eb;
}

.menu-item-checkbox.checked::after {
  content: '';
  width: 8px;
  height: 4px;
  border-left: 2px solid #ffffff;
  border-bottom: 2px solid #ffffff;
  transform: rotate(-45deg) translate(1px, -1px);
}

.context-menu-item.checkbox-item {
  justify-content: flex-start;
  gap: 8px;
}

.context-menu-item.checkbox-item:hover .menu-item-checkbox {
  border-color: #2563eb;
}
</style>
