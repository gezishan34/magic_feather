<template>
  <div class="compact-top-sidebar" :class="{ collapsed: isCollapsed }">
    <!-- 主功能栏 -->
    <div class="compact-sidebar-main">
      <!-- 折叠/展开：置于整条工具栏最左侧 -->
      <button
        type="button"
        class="compact-toggle-btn"
        :title="isCollapsed ? '展开工具栏' : '收起工具栏'"
        @click="toggleSidebar"
      >
        {{ isCollapsed ? '>' : '<' }}
      </button>

      <div class="compact-function-buttons">
        <button 
          class="compact-btn icon-btn exit-btn"
          @click="handleExit"
          title="退出"
        >
          <svg class="compact-icon" viewBox="0 0 24 24">
            <path d="M10.09 15.59L11.5 17l5-5-5-5-1.41 1.41L12.67 11H3v2h9.67l-2.58 2.59zM19 3H5c-1.11 0-2 .9-2 2v4h2V5h14v14H5v-4H3v4c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2z" fill="currentColor"/>
          </svg>
          <span v-if="!isCollapsed" class="btn-text">退出</span>
        </button>
        
        <button 
          class="compact-btn icon-btn"
          @click="handleImport"
          title="导入文件"
          :disabled="isLoading"
        >
          <svg class="compact-icon" viewBox="0 0 24 24">
            <path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z" fill="currentColor"/>
          </svg>
          <span v-if="!isCollapsed" class="btn-text">导入</span>
          <input 
            type="file" 
            ref="importInputRef"
            class="file-input"
            accept=".mf.json"
            @change="onFileSelected"
            style="display: none;"
          />
        </button>
        
        <button 
          class="compact-btn icon-btn"
          @click="handleExport"
          title="导出文件"
        >
          <svg class="compact-icon" viewBox="0 0 24 24">
            <path d="M19 12v7H5v-7H3v7c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2v-7h-2zm-6 .67l2.59-2.58L17 11.5l-5 5-5-5 1.41-1.41L11 12.67V3h2z" fill="currentColor"/>
          </svg>
          <span v-if="!isCollapsed" class="btn-text">导出</span>
        </button>
        
        <button 
          class="compact-btn icon-btn"
          @click="handleSave"
          title="保存"
          :disabled="isSaving"
        >
          <svg class="compact-icon" viewBox="0 0 24 24">
            <path d="M17 3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V7l-4-4zm-5 16c-1.66 0-3-1.34-3-3s1.34-3 3-3 3 1.34 3 3-1.34 3-3 3zm3-10H5V5h10v4z" fill="currentColor"/>
          </svg>
          <span v-if="!isCollapsed" class="btn-text">
            {{ isSaving ? '保存中...' : '保存' }}
          </span>
        </button>
        
      </div>
    </div>

    
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { ElMessage, ElMessageBox } from 'element-plus';
import router from '@/router';
import { FileUtil } from '@/utils/generalUtil';
import { stage } from '@/rainbow';

// 状态
const isCollapsed = ref<boolean>(true);  //侧边栏是否折叠
const isLoading = ref<boolean>(false);  //是否加载中
const isSaving = ref<boolean>(false);  //是否保存中
const importInputRef = ref<HTMLInputElement>();

// 定义组件
const emit = defineEmits<{
    (e: 'click-save'): void,
    (e: 'click-export'): void
}>()

// 切换侧边栏展开/折叠
function toggleSidebar() {
  isCollapsed.value = !isCollapsed.value;
}

// 处理导入
function handleImport() {
  if (importInputRef.value) {
    importInputRef.value.click();
  }
}

// 处理文件选择
async function onFileSelected(event: Event) {
  const input = event.target as HTMLInputElement;
  if (!input.files || input.files.length === 0) return;

  const file:File = input.files[0]!;
  if(!file.name.endsWith('.mf.json')){
    ElMessage.error("请选择.mf.json文件");
    return;
  }
  try{
    const fileContent = await FileUtil.readFileAsText(file);
    stage?.importJsonStr(fileContent);
    ElMessage.success('文件导入成功');
  }catch(err){
    ElMessage.error('文件读取失败');
    console.error(err);
  }finally{
    input.value = '';  //重置文件输入框
    isLoading.value = false;
  }
}

// 处理导出
function handleExport() {
  emit('click-export');
}

// 处理保存
function handleSave() {
  emit('click-save');
}

// 处理退出
async function handleExit() {
  try{
    await ElMessageBox.confirm(
      `确定退出，修改可能未保存？`,
      '确认操作',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    );
    router.back();
  }catch{
   
  }
  
}

// 组件挂载时初始化
onMounted(() => {
  const savedState = localStorage.getItem('compactTopSidebarCollapsed');
  if (savedState !== null) {
    isCollapsed.value = savedState === 'true';
  }
});

</script>

<style scoped>
.compact-top-sidebar {
  position: fixed;
  top: 15px;
  left: 15px;
  z-index: 1001;
  transition: all 0.25s ease;
}

.compact-sidebar-main {
  display: flex;
  align-items: center;
  background: var(--editor-glass-bg);
  border: 1px solid var(--editor-glass-border-outer);
  border-radius: 8px;
  box-shadow: var(--editor-glass-shadow);
  backdrop-filter: var(--editor-glass-blur-toolbar);
  -webkit-backdrop-filter: var(--editor-glass-blur-toolbar);
  padding: 4px;
  gap: 2px;
}

.compact-function-buttons {
  display: flex;
  align-items: center;
  gap: 2px;
  transition: all 0.25s ease;
}

.compact-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 6px 8px;
  background: var(--editor-glass-chip);
  border: 1px solid var(--editor-glass-chip-border);
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s ease;
  color: var(--editor-glass-text);
  min-width: 36px;
  height: 32px;
  font-size: 12px;
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
}

.compact-btn:hover:not(:disabled) {
  background: #eff6ff;
  border-color: rgba(37, 99, 235, 0.35);
  color: var(--editor-glass-accent);
  transform: translateY(-1px);
}

.compact-btn:active:not(:disabled) {
  transform: translateY(0);
}

.compact-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.icon-btn {
  gap: 4px;
}

.compact-icon {
  width: 16px;
  height: 16px;
  flex-shrink: 0;
}

.btn-text {
  white-space: nowrap;
  font-size: 11px;
  font-weight: 500;
}

.exit-btn {
  color: #dc2626;
  border-color: rgba(252, 165, 165, 0.85);
}

.exit-btn:hover:not(:disabled) {
  background: #fee2e2;
  border-color: #fca5a5;
  color: #b91c1c;
}

.compact-toggle-btn {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--editor-glass-chip);
  border: 1px solid var(--editor-glass-chip-border);
  border-radius: 6px;
  cursor: pointer;
  color: var(--editor-glass-text);
  transition: all 0.2s ease;
  margin-right: 2px;
  flex-shrink: 0;
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
}

.compact-toggle-btn:hover {
  background: #eff6ff;
  border-color: rgba(37, 99, 235, 0.35);
  color: var(--editor-glass-accent);
  box-shadow:
    0 3px 12px rgba(55, 85, 150, 0.1),
    inset 0 1px 0 rgba(255, 255, 255, 0.9);
}

.toggle-icon {
  width: 16px;
  height: 16px;
}

/* 折叠状态 */
.compact-top-sidebar.collapsed .compact-function-buttons {
  width: 0;
  opacity: 0;
  overflow: hidden;
}

.compact-top-sidebar.collapsed .compact-sidebar-main {
  padding: 4px;
}

.status-bubble {
  position: absolute;
  top: 100%;
  left: 0;
  margin-top: 4px;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 11px;
  white-space: nowrap;
  animation: fadeInUp 0.2s ease;
  z-index: 1002;
}

.status-bubble.success {
  background: #d1fae5;
  color: #065f46;
  border: 1px solid #a7f3d0;
}

.status-bubble.error {
  background: #fee2e2;
  color: #991b1b;
  border: 1px solid #fecaca;
}

.status-bubble.info {
  background: #dbeafe;
  color: #1e40af;
  border: 1px solid #bfdbfe;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(-5px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
