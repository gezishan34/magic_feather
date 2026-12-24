<template>
  <div class="bottombar-container" :class="{ closed: !open }">
    <aside class="bottombar" role="complementary">
      <h3 class="title">样式设置</h3>
      
      <div class="style-section">
        <div class="row-item">
          <label class="style-label">描边颜色</label>
          <el-color-picker 
            class="item"
            v-model="style.strokeStyle" 
            @change="updateStyle"
            show-alpha
            size="small"
          />
        </div>
        
        <div class="row-item">
          <label class="style-label">填充颜色</label>
          <el-color-picker 
            class="item"
            v-model="style.fillStyle" 
            @change="updateStyle"
            show-alpha
            size="small"
          />
        </div>
        
        <div class="col-item">
          <label class="style-label">线条粗细</label>
          <el-slider 
            class="item"
            v-model="style.lineWidth" 
            @change="updateStyle"
            :min="1" 
            :max="20" 
            :step="1"
            size="small"
          />
          <span class="value-display">{{ style.lineWidth }}</span>
        </div>
        
        <div class="col-item">
          <label class="style-label">线条类型</label>
          <el-select 
            class="item"
            v-model="style.lineType" 
            @change="updateStyle"
            placeholder="选择线条类型"
            size="small"
            style="width: 120px;"
          >
            <el-option label="实线" value="solid" />
            <el-option label="虚线" value="dashed" />
          </el-select>
        </div>
        
        <div class="col-item">
          <label class="style-label">透明度</label>
          <el-slider 
            class="item"
            v-model="style.globalAlpha" 
            @change="updateStyle"
            :min="0" 
            :max="1" 
            :step="0.01"
            size="small"
          />
          <span class="value-display">{{ style.globalAlpha.toFixed(1) }}</span>
        </div>
        
      </div>
    </aside>
    
    <!-- 将按钮整合到底部栏容器中，与底部栏一起移动 -->
    <button 
      class="toggle" 
      @click="toggle" 
      :aria-expanded="open"
    >
      <span v-if="open">▼</span>
      <span v-else>▲</span>
    </button>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue';
import { mouseContext } from '../rainbow';

  // 样式状态
  const open = ref<boolean>(true);
  const style = reactive({
    strokeStyle: '#000000',  //描边颜色（默认黑色边框）
    fillStyle: '#ffffff',  //填充颜色（默认白色填充）
    lineWidth: 2,  //线宽
    lineType: 'solid',  //线条类型
    globalAlpha: 1.0,  //透明度
  });

  // 切换底部栏显示/隐藏
  function toggle() {
    open.value = !open.value;
  }

  // 更新样式
  function updateStyle() {
    
    // 调用rainbow库的方法更新选中图形样式
    try {
      mouseContext.setStyle(style);
    } catch (e) {
      console.warn('更新图形样式出错：', e);
    }
  }
</script>

<style scoped>
/* 大盒子容器 */
.bottombar-container {
    position: fixed;
    bottom: 0;
    left: 27vw;
    width: 46vw;
    z-index: 1000;
    display: flex;
    justify-content: center;
    transition: transform 200ms ease;
}

/* 收起时整个容器一起移动 */
.bottombar-container.closed {
  transform: translateY(150px); /* 向下移动整个容器（包括按钮） */
  pointer-events: none;
}

/* 确保按钮始终可以点击 */
.bottombar-container .toggle {
  pointer-events: auto;
}

/* 收起时按钮依然可以点击 */
.bottombar-container.closed .toggle {
  pointer-events: auto;
}

.bottombar {
  width: 800px;
  height: 150px;
  padding: 16px;
  background: var(--editor-glass-bg);
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  border-radius: 8px 8px 0 0;
  border: 1px solid var(--editor-glass-border-outer);
  border-bottom: none;
  backdrop-filter: var(--editor-glass-blur);
  -webkit-backdrop-filter: var(--editor-glass-blur);
  box-shadow: var(--editor-glass-shadow);
}

/* 标题样式 */
.title {
  margin: 0 0 10px 0;
  font-size: 14px;
  color: var(--editor-glass-text);
  font-weight: 600;
}

/* 样式设置区域 */
.style-section {
    padding: 0 10px 0 10px;  /*设置上、右、下、左内边距*/
    display: grid;
    box-sizing: border-box;
    justify-content: center;
    grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
    gap: 10px;
    overflow: hidden; /* 所有方向溢出内容隐藏 */
    flex: 1;
}

.row-item {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 8px;
}

.col-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
}
.col-item el-select {
    margin: 0 auto;
}

.item {
    display: block;
    max-width: 0 auto;
}

.style-label {
  font-size: 13px;
  color: var(--editor-glass-text-muted);
  font-weight: 500;
}

.value-display {
  font-size: 12px;
  color: var(--editor-glass-text-muted);
  margin-left: 8px;
}

/* 半圆形状切换按钮 - 与底部栏一起移动 */
.toggle {
  width: 70px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--editor-glass-bg-soft);
  color: var(--editor-glass-text);
  border: 1px solid var(--editor-glass-border-outer);
  border-bottom: none;
  cursor: pointer;
  border-radius: 18px 18px 0 0;
  box-shadow: var(--editor-glass-shadow-toggle);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
  transition: background-color 0.2s ease, box-shadow 0.2s ease, color 0.2s ease;
  position: absolute;
  top: -36px;
  left: 50%;
  transform: translateX(-50%);
}

/* 底部栏收起时按钮样式调整 */
.bottombar-container.closed .toggle {
  border-bottom: none;
  border-radius: 18px 18px 0 0;
  /* box-shadow: 0 -2px 4px rgba(0, 0, 0, 0.05); */
}

/* 切换按钮悬停效果 */
.toggle:hover {
  background: var(--editor-glass-chip-hover);
  color: var(--editor-glass-accent);
  box-shadow:
    0 -4px 18px rgba(55, 85, 150, 0.09),
    inset 0 1px 0 rgba(255, 255, 255, 0.88);
}

/*切换按钮点击效果 */
.toggle:active {
  background: rgba(255, 255, 255, 0.5);
}

/* 滚动条（浅色面板） */
.style-section::-webkit-scrollbar {
  width: 6px;
}

.style-section::-webkit-scrollbar-track {
  background: rgba(230, 235, 245, 0.7);
  border-radius: 3px;
}

.style-section::-webkit-scrollbar-thumb {
  background: rgba(160, 175, 205, 0.55);
  border-radius: 3px;
}

.style-section::-webkit-scrollbar-thumb:hover {
  background: rgba(130, 148, 185, 0.65);
}

.bottombar :deep(.el-slider__runway) {
  background-color: rgba(55, 75, 120, 0.12);
}

.bottombar :deep(.el-slider__bar) {
  background: linear-gradient(90deg, #3b6fc8, #5b8def);
}

.bottombar :deep(.el-input__wrapper),
.bottombar :deep(.el-select .el-input__wrapper) {
  background-color: rgba(255, 255, 255, 0.72);
  box-shadow: 0 0 0 1px rgba(200, 210, 230, 0.65) inset;
}

.bottombar :deep(.el-input__inner),
.bottombar :deep(.el-select .el-input__inner) {
  color: var(--editor-glass-text);
}
</style>
