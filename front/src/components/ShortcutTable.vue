<template>
  <div class="shortcut-modal-container" :class="{ 'modal-open': visible }">
    <!-- 遮罩层 -->
    <div 
      class="modal-backdrop" 
      v-if="visible"
      @click="close"
    ></div>
    
    <!-- 弹窗内容 -->
    <div 
      class="modal-content" 
      :class="{ 'modal-visible': visible }"
      role="dialog"
      aria-modal="true"
    >
      <div class="modal-header">
        <h3 class="modal-title">快捷键说明</h3>
        <button 
          class="close-btn" 
          @click="close"
          aria-label="关闭"
        >
          <svg class="close-icon" aria-hidden="true">
            <use :xlink:href="spriteIconHref(IconId.Close)"></use>
          </svg>
        </button>
      </div>
      
      <div class="modal-body">
        <div class="shortcut-grid">
          <div class="shortcut-item" v-for="(item, index) in shortcuts" :key="index">
            <span class="shortcut-key">{{ item.key }}</span>
            <span class="shortcut-desc">{{ item.description }}</span>
          </div>
        </div>
      </div>
      
      <div class="modal-footer">
        <button class="confirm-btn" @click="close">知道了</button>
      </div>
    </div>
    
    <!-- 触发按钮 -->
    <el-tooltip content="快捷键帮助" placement="left" :show-after="250" :disabled="visible">
      <button
        class="trigger-btn"
        @click="toggle"
        aria-label="显示快捷键"
      >
        <svg class="trigger-icon" aria-hidden="true">
          <use :xlink:href="spriteIconHref(IconId.Keyboard)"></use>
        </svg>
      </button>
    </el-tooltip>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { IconId, spriteIconHref } from '@/icons/registry';

// 快捷键数据
const shortcuts = [
    { key: '滚轮', description: '上下移动画布' },
    { key: 'Ctrl + 滚轮', description: '放缩画布' },
    { key: 'Shift + 滚轮', description: '左右移动画布' },
    { key: 'Backspace/Delete', description: '删除选中元素' },
    { key: 'Ctrl + Z', description: '撤销' },
    { key: 'Ctrl + Y', description: '还原' },
    { key: 'Ctrl + C', description: '复制' },
    { key: 'Ctrl + X', description: '剪切' },
    { key: 'Ctrl + V', description: '粘贴' },
    { key: 'Ctrl + A', description: '全选' },
    { key: 'Ctrl + G', description: '组合' },
    { key: 'Ctrl + Shift + G', description: '解除组合' },
    { key: 'Ctrl + ]', description: '置于顶层' },
    { key: 'Ctrl + [', description: '置于底层' },
    { key: 'Ctrl + Shift + ]', description: '上移一层' },
    { key: 'Ctrl + Shift + [', description: '下移一层' },
    { key: 'Ctrl + L', description: '清除画布' },
    { key: '空格', description: '进入拖拽状态' },
    { key: '← ↑ → ↓', description: '移动图元' }
];

// 弹窗状态
const visible = ref<boolean>(false);

// 切换弹窗显示/隐藏
function toggle() {
  visible.value = !visible.value;
}

// 关闭弹窗
function close() {
  visible.value = false;
}

// 监听ESC键关闭弹窗
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && visible.value) {
    close();
  }
});
</script>

<style scoped>
/* 容器样式 */
.shortcut-modal-container {
  position: fixed;
  z-index: 2005; /* 确保在其他UI之上，位于右侧收起栏底部 */
  bottom: 12px;
  right: 4px;
}

/* 遮罩层 */
.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(2px);
  transition: opacity 0.3s ease;
  opacity: 0;
  pointer-events: none;
}

.modal-open .modal-backdrop {
  opacity: 1;
  pointer-events: auto;
}

/* 弹窗内容 */
.modal-content {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%) scale(0.9);
  width: 600px;
  max-width: 90vw;
  background-color: #f7f7f8;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  transition: all 0.3s ease;
  opacity: 0;
  pointer-events: none;
}

.modal-visible {
  transform: translate(-50%, -50%) scale(1);
  opacity: 1;
  pointer-events: auto;
}

/* 弹窗头部 */
.modal-header {
  padding: 16px 20px;
  border-bottom: 1px solid #e6e6e6;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-title {
  margin: 0;
  font-size: 16px;
  color: #333;
  font-weight: 600;
}

/* 关闭按钮 */
.close-btn {
  background: transparent;
  border: none;
  width: 24px;
  height: 24px;
  padding: 0;
  cursor: pointer;
  color: #666;
  transition: color 0.2s ease;
}

.close-btn:hover {
  color: #ef4444;
  border-color: transparent;
}

.close-icon {
  width: 16px;
  height: 16px;
  fill: currentColor;
}

/* 弹窗主体 */
.modal-body {
  padding: 20px;
  max-height: 70vh;
  overflow-y: auto;
}

/* 快捷键网格布局 - 每行两个条目 */
.shortcut-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.shortcut-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px 0;
  border-bottom: 1px dashed #e6e6e6;
}

.shortcut-item:last-child,
.shortcut-item:nth-last-child(2) {
  border-bottom: none;
}

/* 快捷键样式 */
.shortcut-key {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 80px;
  padding: 4px 10px;
  background-color: #fff;
  border: 1px solid #e6e6e6;
  border-radius: 4px;
  font-size: 13px;
  color: #333;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}

/* 快捷键描述 */
.shortcut-desc {
  font-size: 14px;
  color: #666;
  flex: 1;
}

/* 弹窗底部 */
.modal-footer {
  padding: 16px 20px;
  border-top: 1px solid #e6e6e6;
  display: flex;
  justify-content: flex-end;
}

/* 确认按钮 */
.confirm-btn {
  padding: 8px 16px;
  background-color: #2563eb;
  color: #fff;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  transition: background-color 0.2s ease;
}

.confirm-btn:hover {
  background-color: #1d4ed8;
  border-color: transparent;
}

/* 触发按钮 */
.trigger-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  padding: 0;
  background: var(--editor-glass-chip);
  border: 1px solid var(--editor-glass-chip-border);
  border-radius: 6px;
  cursor: pointer;
  color: var(--editor-glass-text);
  transition: all 0.2s ease;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
}

.trigger-btn:hover {
  background-color: #eff6ff;
  color: var(--editor-glass-accent);
  border-color: rgba(37, 99, 235, 0.35);
}

.trigger-icon {
  width: 16px;
  height: 16px;
  color: currentColor;
}

/* 滚动条样式 */
.modal-body::-webkit-scrollbar {
  width: 6px;
}

.modal-body::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 3px;
}

.modal-body::-webkit-scrollbar-thumb {
  background: #ccc;
  border-radius: 3px;
}

.modal-body::-webkit-scrollbar-thumb:hover {
  background: #aaa;
}
</style>