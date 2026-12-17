<template>
  <transition name="batch-actions-slide">
    <div 
      v-if="dialogVisible"
      class="batch-actions-bar"
      :class="{ 'batch-actions-bar-fixed': fixed }"
      :style="customStyle"
    >
      <div class="batch-info">
        <slot name="info">
          <span class="selected-count">
            <el-icon><Select /></el-icon>
             {{ title }}
          </span>
        </slot>
      </div>
      
      <div class="batch-actions">
        <!-- 自定义按钮 -->
        <el-button
          v-for="(btn, index) in buttonConfigs"
          :key="index"
          :type="btn.type"
          :plain="btn.plain !== false"
          :size="btn.size || 'default'"
          :icon="btn.icon"
          :loading="btn.loading"
          :disabled="btn.disabled"
          @click="handleButtonClick(btn, index)"
          class="batch-action-btn"
        >
          {{ btn.text }}
        </el-button>
      </div>
    </div>
  </transition>
</template>

<script setup lang="ts">
import { Select } from '@element-plus/icons-vue'
import { ref, type Component } from 'vue'

// 按钮配置接口
export interface ButtonConfig {
  text: string
  type?: 'primary' | 'success' | 'warning' | 'danger' | 'info' | 'text'
  plain?: boolean
  size?: 'large' | 'default' | 'small'
  icon?: Component
  loading?: boolean
  disabled?: boolean
  handler: () => void | Promise<void>  //按钮的回调
}

// 组件属性
const props = withDefaults(defineProps<{
    title: string  //标题
    buttonConfigs: ButtonConfig[]  // 按钮配置数组
    visible: boolean  // 显隐状态
    fixed?: boolean  // 是否固定在底部
    customStyle?: Record<string, string>  // 自定义样式
}>(), {
  visible: true,
  fixed: false,
  showClearButton: true,
  clearButtonPlain: true,
  size: 'default'
})

// 组件事件
const emit = defineEmits<{
  'button-click': [button: ButtonConfig, index: number]
}>()

const dialogVisible = ref<boolean>(props.visible);
// 处理按钮点击
const handleButtonClick = (btn: ButtonConfig, index: number) => {
  emit('button-click', btn, index)
  btn.handler()
}
</script>

<style scoped>
.batch-actions-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: white;
  border-radius: 12px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
  padding: 16px 24px;
  min-width: 500px;
  z-index: 1000;
  animation: slideUp 0.3s ease;
}

.batch-actions-bar-fixed {
  position: fixed;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
}

.batch-info {
  margin-right: 16px;
  font-weight: 500;
  color: #1e293b;
  display: flex;
  align-items: center;
  gap: 8px;
}

.selected-count {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
}

.selected-count .el-icon {
  color: #7a9ce3;
}

.batch-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  justify-content: flex-end;
}

.batch-action-btn {
  transition: all 0.2s ease;
}

.batch-action-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.clear-selection-btn {
  transition: all 0.2s ease;
}

.clear-selection-btn:hover {
  background: #f1f5f9;
}

/* 动画效果 */
.batch-actions-slide-enter-active,
.batch-actions-slide-leave-active {
  transition: all 0.3s ease;
}

.batch-actions-slide-enter-from,
.batch-actions-slide-leave-to {
  opacity: 0;
  transform: translateX(-50%) translateY(20px);
}

.batch-actions-slide-enter-to,
.batch-actions-slide-leave-from {
  opacity: 1;
  transform: translateX(-50%) translateY(0);
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateX(-50%) translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .batch-actions-bar {
    min-width: calc(100% - 40px);
    left: 20px;
    right: 20px;
    transform: none;
    flex-direction: column;
    gap: 12px;
    padding: 12px 16px;
  }
  
  .batch-actions-bar-fixed {
    transform: none;
    left: 20px;
    right: 20px;
  }
  
  .batch-info {
    width: 100%;
    justify-content: center;
    text-align: center;
  }
  
  .batch-actions {
    width: 100%;
    justify-content: center;
  }
  
  .batch-actions-slide-enter-from,
  .batch-actions-slide-leave-to {
    transform: translateY(20px);
  }
  
  .batch-actions-slide-enter-to,
  .batch-actions-slide-leave-from {
    transform: translateY(0);
  }
}

@media (max-width: 480px) {
  .batch-actions {
    flex-direction: column;
    width: 100%;
  }
  
  .batch-action-btn,
  .clear-selection-btn {
    width: 100%;
  }
}
</style>