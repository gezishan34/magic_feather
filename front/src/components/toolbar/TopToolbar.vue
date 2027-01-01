<template>
  <header class="top-toolbar">
    <div class="top-header">
      <div class="top-header-left">
        <IconButton :icon="IconId.Back" label="返回" @click="handleExit" />

        <el-dropdown trigger="click" placement="bottom-start" @command="handleFileCommand">
          <button type="button" class="file-trigger">
            <svg class="file-trigger-icon" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.File)"></use>
            </svg>
            <span class="file-trigger-text">文件</span>
            <svg class="file-trigger-caret" aria-hidden="true">
              <use :xlink:href="spriteIconHref(IconId.ChevronDown)"></use>
            </svg>
          </button>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="import">
                <svg class="menu-icon" aria-hidden="true">
                  <use :xlink:href="spriteIconHref(IconId.Import)"></use>
                </svg>
                导入
              </el-dropdown-item>
              <el-dropdown-item command="export">
                <svg class="menu-icon" aria-hidden="true">
                  <use :xlink:href="spriteIconHref(IconId.Export)"></use>
                </svg>
                导出
              </el-dropdown-item>
              <el-dropdown-item command="save">
                <svg class="menu-icon" aria-hidden="true">
                  <use :xlink:href="spriteIconHref(IconId.Save)"></use>
                </svg>
                保存
              </el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>

        <div class="header-tabs" role="tablist">
          <span class="header-tab active" role="tab" aria-selected="true">开始</span>
        </div>
      </div>

      <div class="top-header-right">
        <IconButton
          :icon="ribbonOpen ? IconId.ChevronUp : IconId.ChevronDown"
          :label="ribbonOpen ? '收起菜单栏' : '拉出菜单栏'"
          @click="toggleRibbon"
        />
      </div>
    </div>

    <div class="top-ribbon-wrap" :class="{ collapsed: !ribbonOpen }">
      <div class="ribbon-scroll">
        <RibbonQuickActions />
        <RibbonFontGroup />
        <RibbonStyleGroup />
        <RibbonToolsGroup />
        <RibbonArrangeGroup />

        <div class="ribbon-clear-wrap">
          <el-tooltip content="清除画布" placement="bottom" :show-after="250">
            <button
              type="button"
              class="ribbon-clear-btn"
              aria-label="清除画布"
              @click="handleClear"
            >
              <svg class="ribbon-clear-icon" aria-hidden="true">
                <use :xlink:href="spriteIconHref(IconId.Trash)"></use>
              </svg>
            </button>
          </el-tooltip>
        </div>
      </div>
    </div>

    <input
      ref="importInputRef"
      type="file"
      class="file-input"
      accept=".mf.json"
      @change="onFileSelected"
    />
  </header>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import router from '@/router'
import { FileUtil } from '@/utils/generalUtil'
import { stage } from '@/rainbow'
import { IconId, spriteIconHref } from '@/icons/registry'
import IconButton from '@/components/common/IconButton.vue'
import RibbonQuickActions from './RibbonQuickActions.vue'
import RibbonFontGroup from './RibbonFontGroup.vue'
import RibbonStyleGroup from './RibbonStyleGroup.vue'
import RibbonToolsGroup from './RibbonToolsGroup.vue'
import RibbonArrangeGroup from './RibbonArrangeGroup.vue'
import { useEditorLayout } from '@/composables/useEditorLayout'

const emit = defineEmits<{
  (e: 'click-save'): void
  (e: 'click-export'): void
}>()

const { ribbonOpen, toggleRibbon } = useEditorLayout()
const importInputRef = ref<HTMLInputElement>()

function handleFileCommand(command: string) {
  if (command === 'import') {
    importInputRef.value?.click()
  } else if (command === 'export') {
    emit('click-export')
  } else if (command === 'save') {
    emit('click-save')
  }
}

async function onFileSelected(event: Event) {
  const input = event.target as HTMLInputElement
  if (!input.files || input.files.length === 0) return

  const file: File = input.files[0]!
  if (!file.name.endsWith('.mf.json')) {
    ElMessage.error('请选择.mf.json文件')
    return
  }
  try {
    const fileContent = await FileUtil.readFileAsText(file)
    stage?.importJsonStr(fileContent)
    ElMessage.success('文件导入成功')
  } catch (err) {
    ElMessage.error('文件读取失败')
    console.error(err)
  } finally {
    input.value = ''
  }
}

async function handleExit() {
  try {
    await ElMessageBox.confirm('确定退出，修改可能未保存？', '确认操作', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning',
    })
    router.back()
  } catch {
    // 用户取消退出
  }
}

async function handleClear() {
  try {
    await ElMessageBox.confirm('确定清空画布上的所有图元吗？', '确认清除', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning',
    })
    stage?.reset()
  } catch {
    // 用户取消清除
  }
}

onMounted(() => {
  // 保持原组合式工具栏行为：默认展开详细菜单栏
  ribbonOpen.value = true
})
</script>

<style scoped>
.top-toolbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1001;
  box-sizing: border-box;
}

.top-header {
  height: var(--editor-header-h);
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 12px;
  background: var(--editor-glass-bg);
  border-bottom: 1px solid var(--editor-glass-border-outer);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
  box-shadow:
    0 4px 18px rgba(55, 75, 120, 0.08),
    inset 0 1px 0 rgba(255, 255, 255, 0.85);
}

.top-header-left,
.top-header-right {
  display: flex;
  align-items: center;
  gap: 8px;
  height: 100%;
}

.file-trigger {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  height: 32px;
  padding: 0 10px;
  background: var(--editor-glass-chip);
  border: 1px solid var(--editor-glass-chip-border);
  border-radius: 6px;
  color: var(--editor-glass-text);
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
  transition: background-color 0.18s ease, border-color 0.18s ease, color 0.18s ease;
}

.file-trigger:hover {
  background: #eff6ff;
  border-color: rgba(37, 99, 235, 0.35);
  color: var(--editor-glass-accent);
}

.file-trigger-icon {
  width: 16px;
  height: 16px;
}

.file-trigger-caret {
  width: 13px;
  height: 13px;
  margin-left: 2px;
  opacity: 0.7;
}

.file-trigger-text {
  line-height: 1;
}

.menu-icon {
  width: 15px;
  height: 15px;
  margin-right: 8px;
  vertical-align: -2px;
}

.header-tabs {
  display: flex;
  align-items: stretch;
  height: 100%;
  margin-left: 6px;
}

.header-tab {
  position: relative;
  display: inline-flex;
  align-items: center;
  padding: 0 16px;
  font-size: 13px;
  font-weight: 600;
  user-select: none;
}

.header-tab.active {
  color: var(--editor-glass-accent);
}

.header-tab.active::after {
  content: '';
  position: absolute;
  left: 12px;
  right: 12px;
  bottom: 0;
  height: 3px;
  border-radius: 3px 3px 0 0;
  background: linear-gradient(90deg, #3b6fc8, #5b8def);
}

.top-ribbon-wrap {
  height: var(--editor-ribbon-h);
  display: flex;
  align-items: stretch;
  overflow: hidden;
  background: var(--editor-glass-bg);
  border-bottom: 1px solid var(--editor-glass-border-outer);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
  box-shadow: 0 10px 26px rgba(55, 75, 120, 0.09);
  transition: height 0.25s ease, opacity 0.18s ease;
  box-sizing: border-box;
}

.top-ribbon-wrap.collapsed {
  height: 0;
  opacity: 0;
  border-bottom-color: transparent;
  pointer-events: none;
}

.ribbon-scroll {
  flex: 1 1 auto;
  min-width: 0;
  height: 100%;
  box-sizing: border-box;
  display: flex;
  align-items: stretch;
  padding: 4px 12px;
  overflow-x: auto;
  overflow-y: hidden;
  scrollbar-width: thin;
  scrollbar-color: rgba(37, 99, 235, 0.3) transparent;
}

.ribbon-clear-wrap {
  flex-shrink: 0;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 4px 8px 4px 4px;
  margin-left: 4px;
}

.ribbon-clear-btn {
  width: 32px;
  height: 72px;
  padding: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(252, 165, 165, 0.85);
  border-radius: 8px;
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
  cursor: pointer;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
  transition: background-color 0.2s ease, border-color 0.2s ease, color 0.2s ease,
    transform 0.18s ease, box-shadow 0.2s ease;
}

.ribbon-clear-btn:hover {
  background: #fee2e2;
  border-color: #fca5a5;
  color: #b91c1c;
  transform: translateY(-1px);
  box-shadow: 0 4px 14px rgba(220, 38, 38, 0.14);
}

.ribbon-clear-btn:active {
  transform: translateY(0);
}

.ribbon-clear-icon {
  width: 19px;
  height: 19px;
}

.ribbon-scroll::-webkit-scrollbar {
  height: 6px;
}

.ribbon-scroll::-webkit-scrollbar-track {
  background: transparent;
}

.ribbon-scroll::-webkit-scrollbar-thumb {
  background: rgba(37, 99, 235, 0.28);
  border-radius: 3px;
}

.ribbon-scroll :deep(.ribbon-group) {
  position: relative;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  padding: 4px 10px 2px;
}

.ribbon-scroll :deep(.ribbon-group + .ribbon-group)::before {
  content: '';
  position: absolute;
  left: 0;
  top: 10px;
  bottom: 10px;
  width: 1px;
  background: linear-gradient(
    180deg,
    rgba(200, 210, 230, 0.1) 0%,
    rgba(130, 150, 190, 0.38) 50%,
    rgba(200, 210, 230, 0.1) 100%
  );
  box-shadow: 1px 0 0 rgba(255, 255, 255, 0.65);
}

.ribbon-scroll :deep(.group-label) {
  font-size: 11px;
  line-height: 15px;
  color: var(--editor-glass-text-muted);
  white-space: nowrap;
  user-select: none;
  opacity: 0.85;
}

.ribbon-scroll :deep(.group-body) {
  flex: 1;
  min-height: 0;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}

.ribbon-scroll :deep(.ribbon-row) {
  display: flex;
  align-items: center;
  gap: 4px;
}

.ribbon-scroll :deep(.icon-btn) {
  width: 30px;
  height: 30px;
}

.ribbon-scroll :deep(.icon-svg) {
  width: 16px;
  height: 16px;
}

.ribbon-scroll :deep(.el-input__wrapper),
.ribbon-scroll :deep(.el-select .el-input__wrapper) {
  background-color: rgba(255, 255, 255, 0.68);
  box-shadow: 0 0 0 1px rgba(200, 210, 230, 0.65) inset;
  padding: 1px 8px;
}

.ribbon-scroll :deep(.el-select__wrapper) {
  background-color: rgba(255, 255, 255, 0.68);
  box-shadow: 0 0 0 1px rgba(200, 210, 230, 0.65) inset;
  min-height: 26px;
  padding: 2px 8px;
}

.ribbon-scroll :deep(.el-input__inner),
.ribbon-scroll :deep(.el-select__selected-item),
.ribbon-scroll :deep(.el-select .el-input__inner) {
  color: var(--editor-glass-text);
  font-size: 12px;
}

.ribbon-scroll :deep(.el-input-number) {
  width: 84px;
}

.ribbon-scroll :deep(.el-input-number .el-input__wrapper) {
  padding-left: 6px;
  padding-right: 4px;
}

.ribbon-scroll :deep(.el-input-number__decrease),
.ribbon-scroll :deep(.el-input-number__increase) {
  background: rgba(255, 255, 255, 0.55);
  color: var(--editor-glass-text-muted);
  border-color: rgba(200, 210, 230, 0.8);
}

.ribbon-scroll :deep(.el-input-number__decrease:hover),
.ribbon-scroll :deep(.el-input-number__increase:hover) {
  color: var(--editor-glass-accent);
}

.ribbon-scroll :deep(.el-slider__runway) {
  background-color: rgba(55, 75, 120, 0.12);
  height: 4px;
  margin: 8px 0;
}

.ribbon-scroll :deep(.el-slider__bar) {
  background: linear-gradient(90deg, #3b6fc8, #5b8def);
  height: 4px;
}

.ribbon-scroll :deep(.el-slider__button) {
  width: 12px;
  height: 12px;
  border-color: rgba(200, 210, 230, 0.95);
}

.ribbon-scroll :deep(.el-color-picker--small .el-color-picker__trigger) {
  border-color: rgba(200, 210, 230, 0.7);
  padding: 2px;
}

.file-input {
  display: none;
}
</style>
