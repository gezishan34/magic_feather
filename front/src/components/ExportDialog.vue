<template>
  <el-dialog
    v-model="dialogVisible"
    :title="title"
    width="950px"
    :close-on-click-modal="false"
    :show-close="!exporting"
    class="export-dialog-layout"
  >
    <div class="export-dialog-content">
      <!-- 左侧：预览区域 -->
      <div class="left-panel">
        <div class="preview-section">
          <div class="preview-header">
            <h3 class="preview-title">预览</h3>
            <div class="preview-actions">
                <el-button 
                  size="small" 
                  circle
                  @click="refreshPreview"
                  :loading="refreshingPreview"
                >
                  <el-icon v-if="!refreshingPreview"><Refresh /></el-icon>
                </el-button>
                <el-button 
                  size="small" 
                  circle
                  @click="zoomIn"
                  :disabled="zoomLevel >= 2"
                >
                  <el-icon><ZoomIn /></el-icon>
                </el-button>
                <el-button 
                  size="small" 
                  circle
                  @click="zoomOut"
                  :disabled="zoomLevel <= 0.5"
                >
                  <el-icon><ZoomOut /></el-icon>
                </el-button>
            </div>
          </div>
          
          <div class="preview-container">
            <!-- 预览画布区域 -->
            <div 
            class="preview-canvas"
            :style="previewStyle"
            >
              <img 
              class="img"
              :src="imgUrl"
              alt="预览图片"
              >
            </div>
            <!-- 缩放比例显示 -->
            <div class="zoom-indicator">
              {{ (zoomLevel * 100).toFixed(0) }}%
            </div>
          </div>
          
          <!-- 缩放控制条 -->
          <div class="zoom-control">
            <el-slider
              v-model="zoomLevel"
              :min="0.5"
              :max="2"
              :step="0.1"
              :show-tooltip="false"
              @input="handleZoomChange"
            />
            <div class="zoom-labels">
              <span class="zoom-label">50%</span>
              <span class="zoom-label">100%</span>
              <span class="zoom-label">150%</span>
              <span class="zoom-label">200%</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 右侧：设置区域 -->
      <div class="right-panel">
        <!-- 导出选项区域 -->
        <div class="export-settings">
          <!-- 导出格式选择 -->
          <div class="settings-section">
            <div class="section-header">
              <h3 class="section-title">导出格式</h3>
            </div>
            <div class="format-options">
              <el-radio-group v-model="exportOptions.format" class="format-grid">
                <el-radio 
                v-for="format in availableFormats" 
                :key="format.value"
                :value="format.value"
                :disabled="format.disabled"
                class="format-option"
                >
                  <div class="format-option-content" :class="{ active: exportOptions.format === format.value }">
                      <div class="format-icon-wrapper">
                      <component :is="format.icon" class="format-icon" />
                      </div>
                      <el-tooltip :content="format.tip" placement="bottom">
                          <span class="format-name">{{ format.label }}</span>
                      </el-tooltip>
                  </div>
                </el-radio>
              </el-radio-group>
            </div>
          </div>

          <!-- 导出设置选项 -->
          <div class="settings-section">
            <div class="section-header">
              <h3 class="section-title">导出设置</h3>
            </div>
            <div class="export-options">
              <!-- 仅选中内容 -->
              <div class="option-item">
                <el-checkbox v-model="exportOptions.isSelectedOnly">
                  仅选中
                </el-checkbox>
                <el-checkbox v-model="exportOptions.isAssistLine">
                  辅助线
                </el-checkbox>
                <el-checkbox v-model="exportOptions.isBackground">
                  背景
                </el-checkbox>
                <el-color-picker
                  style="margin-top: 3px;" 
                  :class="{'lucency': !exportOptions.isBackground}"
                  v-model="exportOptions.backgroundColor" 
                  show-alpha
                  size="small"
                />
                
              </div>
            </div>
          </div>

          <!-- JPEG质量调节（仅在JPEG格式下显示） -->
          <div v-if="exportOptions.format === 'image/jpeg'" class="settings-section">
            <div class="section-header">
              <h3 class="section-title">JPEG 质量</h3>
              <span v-if="exportOptions.quality" class="quality-value">{{ (exportOptions.quality * 100).toFixed(0) }}%</span>
            </div>
            <div class="quality-control">
              <el-slider
                v-model="exportOptions.quality"
                :min="0.1"
                :max="1.0"
                :step="0.01"
                :show-tooltip="false"
                @input="handleQualityChange"
              />
              <div class="quality-scale">
                <span class="scale-label">低</span>
                <span class="scale-label">中</span>
                <span class="scale-label">高</span>
                <span class="scale-label">最佳</span>
              </div>
            </div>
          </div>

          <!-- 文件名输入 -->
          <div class="settings-section">
            <div class="section-header">
              <h3 class="section-title">文件名称</h3>
            </div>
            <div class="filename-input">
              <el-input
                v-model="fileName"
                placeholder="请输入文件名"
                size="large"
                clearable
              >
                <template #append>
                  <span class="file-extension">.{{ suffix(exportOptions.format) }}</span>
                </template>
              </el-input>
            </div>
          </div>
          
        </div>
      </div>
    </div>

    <!-- 弹窗底部操作按钮 -->
    <template #footer>
      <span class="dialog-footer">
        <el-button 
          @click="handleCancel"
          :disabled="exporting"
          size="large"
        >
          取消
        </el-button>
        <el-button 
          type="primary" 
          @click="handleExport"
          :loading="exporting"
          :disabled="!canExport"
          size="large"
        >
          {{ exportButtonText }}
        </el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive, computed, watch } from 'vue'
import { 
  Picture,
  Files,
  Camera,
  DataBoard,
  Refresh,
  ZoomIn,
  ZoomOut,
  CopyDocument,
  InfoFilled,
  QuestionFilled
} from '@element-plus/icons-vue'
import { stage, type IExportOption } from '@/rainbow'
import { ElMessage } from 'element-plus'
import { ExportFormat } from '@/check/types'

// 定义组件属性
interface Props {
  visible: boolean  //是否显示弹窗
  defaultFileName?: string  //默认文件名
  defaultFormat?: ExportFormat  //默认导出格式
  defaultQuality?: number  // 默认JPEG质量
  title?: string  //弹窗标题
  showPreview?: boolean  //是否显示预览区域
  allowedFormats?: ExportFormat[]  //允许导出的格式
  showExamplePreview?: boolean  //是否显示示例预览
  blob?: Blob|null  //预览的Blob对象
}


const suffix = (format: ExportFormat) =>{
    switch (format) {
      case ExportFormat.PNG:
        return 'png'
      case ExportFormat.SVG:
        return 'svg'
      case ExportFormat.JPEG:
        return 'jpg'
      case ExportFormat.JSON:
        return 'mf.json'
    }
};

// 导出选项
interface ExportOptions {
  format: ExportFormat  //导出格式
  fileName: string  //文件名
  quality?: number  //JPEG质量
  isSelectedOnly?: boolean  //是否仅导出选中内容
  isAssistLine?: boolean  //是否导出辅助线
  isBackground?: boolean  //是否包含背景
  backgroundColor?: string  //背景颜色
}

// 属性默认值
const props = withDefaults(defineProps<Props>(), {
  visible: false,
  defaultFileName: '魔法绘图',
  defaultFormat: ExportFormat.PNG,
  defaultQuality: 0.9,
  title: '导出文件',
  showPreview: true,
  allowedFormats: () => [ExportFormat.PNG, ExportFormat.SVG, ExportFormat.JPEG, ExportFormat.JSON],
  showExamplePreview: true,
  blob: null
})

// 定义组件事件
const emit = defineEmits<{
  'update:visible': [value: boolean],
  'create': [callback: (blob: Blob|null) => void],
  'load': [option: IExportOption],
}>();



// 响应式数据
const dialogVisible = ref(props.visible);  //显隐控制
const fileName = ref(props.defaultFileName);  //文件名
const zoomLevel = ref(1.0);  //预览缩放倍数
const refreshingPreview = ref(false);  //是否正在刷新预览
const exporting = ref(false);  //是否正在导出
const exportBlob = ref<Blob>();
emit('create',(blob: Blob|null)=>{
  if(blob){
    exportBlob.value = blob;
  }
});
const imgUrl = computed(() => {
  const temp = exportBlob.value ? URL.createObjectURL(exportBlob.value) : '';
  return temp;
});

// 导出选项
const exportOptions = reactive<IExportOption>({
  format: props.defaultFormat,
  quality: props.defaultQuality,  //JPEG质量
  isSelectedOnly: false,  //是否仅导出选中内容
  isAssistLine: false,  //是否导出辅助线
  isBackground: true,  //是否包含背景
  backgroundColor: '#ffffff'  //背景颜色
})

watch(exportOptions, (newVal) => {
  emit('load', exportOptions);
})

// 可用格式配置
const availableFormats = computed(() => {
  const formats = [
    {
      value: ExportFormat.PNG,
      label: 'PNG',
      icon: Picture,
      disabled: !props.allowedFormats.includes(ExportFormat.PNG),
      tip: '无损格式'
    },
    {
      value: ExportFormat.SVG,
      label: 'SVG',
      icon: Files,
      disabled: !props.allowedFormats.includes(ExportFormat.SVG),
      tip: '矢量图，可无损缩放'
    },
    {
      value: ExportFormat.JPEG,
      label: 'JPEG',
      icon: Camera,
      disabled: !props.allowedFormats.includes(ExportFormat.JPEG),
      tip: `可压缩画质`
    },
    {
      value: ExportFormat.JSON,
      label: 'JSON',
      icon: DataBoard,
      disabled: !props.allowedFormats.includes(ExportFormat.JSON),
      tip: '包含项目数据，可用于导入'
    }
  ]
  
  return formats.filter(format => !format.disabled)
})

// 预览样式
const previewStyle = computed(() => {
  return {
    transform: `scale(${zoomLevel.value})`,
    transformOrigin: 'center center'
  }
})

// 导出按钮文本
const exportButtonText = computed(() => {
  if (exporting.value) {
    return '正在导出...'
  }
  return `导出为 .${suffix(exportOptions.format)}`
})

// 是否禁止导出
const canExport = computed(() => {
  if (exporting.value) return false
  if (!fileName.value.trim()) return false
  return true
})

// 监听visible属性变化
watch(() => props.visible, (newVal) => {
  dialogVisible.value = newVal
  if (newVal) {
    resetForm()
  }
})

// 监听dialogVisible变化，同步到父组件
watch(dialogVisible, (newVal) => {
  emit('update:visible', newVal)
})

// 重置表单
const resetForm = () => {
  fileName.value = props.defaultFileName;
  exportOptions.format = props.defaultFormat;
  exportOptions.quality = props.defaultQuality;
  exportOptions.isSelectedOnly = false;
  exportOptions.isAssistLine = false;
  exportOptions.isBackground = true;
  zoomLevel.value = 1.0;
  exporting.value = false;
  emit('load', exportOptions);
}

// 刷新预览
const refreshPreview = () => {
  refreshingPreview.value = true
  // 模拟刷新预览
  setTimeout(() => {
    refreshingPreview.value = false
  }, 500)
}

// 放大
const zoomIn = () => {
  if (zoomLevel.value < 2) {
    zoomLevel.value = Math.min(2, zoomLevel.value + 0.1)
  }
}

// 缩小
const zoomOut = () => {
  if (zoomLevel.value > 0.5) {
    zoomLevel.value = Math.max(0.5, zoomLevel.value - 0.1)
  }
}

// 处理缩放变化
const handleZoomChange = (value: number) => {
  zoomLevel.value = value
}

// 处理质量变化
const handleQualityChange = (value: number) => {
  exportOptions.quality = value
}

// 处理取消
const handleCancel = () => {
  dialogVisible.value = false
}

// 处理导出
const handleExport = () => {
  if (!exportBlob.value||!stage?.save()){
    ElMessage.error('导出失败!，文档数据为空');
    return
  }
  if (!canExport.value) return
  
  exporting.value = true
  
  // 创建下载链接
  const downloadLink = document.createElement('a');

  // 将Blob转为临时URL
  const target = exportOptions.format === ExportFormat.JSON ? new Blob([stage?.save()||''], { type: 'application/json' }) : exportBlob.value;
  const blobUrl = URL.createObjectURL(target);

  // 设置下载属性：文件名+格式
  downloadLink.download = `${fileName.value}.${suffix(exportOptions.format)}`;
  // 绑定Blob URL到链接
  downloadLink.href = blobUrl;

  // 触发下载
  downloadLink.click();

  // 关键：释放Blob URL，避免内存泄漏
  URL.revokeObjectURL(blobUrl);
  // 移除临时创建的链接（可选，不影响功能）
  downloadLink.remove();

  // 导出成功提示
  ElMessage.success('导出成功!');
  exporting.value = false
}

// 暴露方法给父组件
defineExpose({
  // 打开弹窗
  open: () => {
    dialogVisible.value = true
    resetForm()
  },
  // 关闭弹窗
  close: () => {
    dialogVisible.value = false
  },
  
})
</script>

<style scoped>
/* 弹窗整体样式 */
.export-dialog-layout :deep(.el-dialog) {
  border-radius: 12px;
  box-shadow: 0 12px 48px rgba(0, 0, 0, 0.15);
}

.export-dialog-layout :deep(.el-dialog__header) {
  padding: 20px 24px;
  border-bottom: 1px solid #e2e8f0;
  margin-right: 0;
}

.export-dialog-layout :deep(.el-dialog__title) {
  font-size: 1.25rem;
  font-weight: 600;
  color: #1e293b;
}

.export-dialog-layout :deep(.el-dialog__body) {
  padding: 0;
  max-height: 75vh;
  overflow-y: auto;
}

.export-dialog-layout :deep(.el-dialog__footer) {
  padding: 16px 24px;
  border-top: 1px solid #e2e8f0;
}

.dialog-footer {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  width: 100%;
}

/* 左右布局容器 */
.export-dialog-content {
  display: flex;
  height: 500px;
  width: 800px;
  /* overflow: hidden; */
}

/* 左侧面板：预览区域 */
.left-panel {
  flex: 0 0 60%;
  display: flex;
  flex-direction: column;
  background: #f8fafc;
}

/* 预览区域 */
.preview-section {
  flex: 1;
  display: flex;
  flex-direction: column;
  padding: 20px;
}

.preview-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.preview-title {
  font-size: 1rem;
  font-weight: 600;
  color: #1e293b;
  margin: 0;
}

.preview-actions {
  display: flex;
  gap: 8px;
}

/* 预览容器 */
.preview-container {
    flex: 1;
    border-radius: 8px;
    background: white;
    border: 1px solid #e2e8f0;
    overflow: hidden;
    margin-bottom: 16px;
    position: relative;
}

.preview-canvas {
  /* position: absolute; */
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.2s ease;
    background-color: #fff;
    background-image: 
      linear-gradient(45deg, #e0e0e0 25%, transparent 25%, transparent 75%, #e0e0e0 75%, #e0e0e0),
      linear-gradient(45deg, #e0e0e0 25%, transparent 25%, transparent 75%, #e0e0e0 75%, #e0e0e0);
    background-size: 20px 20px;
    background-position: 0 0, 10px 10px;
}

.img{
    max-width: 500px;  /* 最大宽度 500px */
    max-height: 400px; /* 最大高度 400px */
    width: auto;       /* 宽度自适应比例 */
    height: auto;      /* 高度自适应比例 */
}

/* 缩放指示器 */
.zoom-indicator {
  position: absolute;
  bottom: 12px;
  right: 12px;
  background: rgba(0, 0, 0, 0.7);
  color: white;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

/* 缩放控制 */
.zoom-control {
  padding: 0 8px;
}

.zoom-control :deep(.el-slider__runway) {
  background-color: #e2e8f0;
  height: 6px;
}

.zoom-control :deep(.el-slider__bar) {
  background: linear-gradient(90deg, #7a9ce3, #5a8ce0);
  height: 6px;
}

.zoom-control :deep(.el-slider__button) {
  width: 16px;
  height: 16px;
  border: 2px solid #7a9ce3;
  background-color: white;
}

.zoom-labels {
  display: flex;
  justify-content: space-between;
  margin-top: -2px;
  font-size: 11px;
  color: #94a3b8;
}

.zoom-label {
  font-size: 11px;
}

/* 右侧面板：设置区域 */
.right-panel {
    flex: 0 0 40%;
    display: flex;
    flex-direction: column;
    overflow-y: auto;
    padding: 20px;
}

.export-settings {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

/* 设置区域通用样式 */
.settings-section {
    margin-bottom: 0;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.section-title {
  font-size: 14px;
  font-weight: 600;
  color: #1e293b;
  margin: 0;
}

.quality-value {
  font-size: 14px;
  font-weight: 600;
  color: #7a9ce3;
}

/* 格式选项 */
.format-grid {
    display: flex;
    justify-content: space-between;
}

.format-option {
  margin: 4px;
  height: auto;
}

.format-option :deep(.el-radio__input) {
  display: none;
}

.format-option :deep(.el-radio__label) {
  padding: 0;
}

.format-option-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 12px;
  border: 2px solid #e2e8f0;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.format-option-content:hover {
  background: #f1f4f8;
}

.format-option-content.active {
  background: #c1d8f7;
}

.format-option :deep(.el-radio.is-checked .format-option-content) {
  border-color: #7a9ce3;
  background: #f1f7ff;
}

.format-icon-wrapper {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: #f1f5f9;
  color: #64748b;
  margin-bottom: 8px;
}

.format-option :deep(.el-radio.is-checked .format-icon-wrapper) {
  background: #7a9ce3;
  color: white;
}

.format-name {
    font-size: 13px;
    font-weight: 500;
    color: #475569;
}

.format-option :deep(.el-radio.is-checked .format-name) {
  color: #7a9ce3;
  font-weight: 600;
}

/* 导出选项 */
.export-options {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.option-item {
  display: flex;
  justify-content: center;
  gap: 8px;
}

/* JPEG质量控制 */
.quality-control {
  margin-top: 8px;
}

.quality-control :deep(.el-slider__runway) {
  background-color: #e2e8f0;
  height: 6px;
}

.quality-control :deep(.el-slider__bar) {
  background: linear-gradient(90deg, #ef4444, #f59e0b, #10b981, #7a9ce3);
  height: 6px;
}

.quality-control :deep(.el-slider__button) {
  width: 16px;
  height: 16px;
  border: 2px solid #7a9ce3;
  background-color: white;
}

.quality-scale {
  display: flex;
  justify-content: space-between;
  margin-top: 6px;
  font-size: 11px;
  color: #94a3b8;
}

.scale-label {
  font-size: 11px;
}

/* 文件名输入 */
.filename-input {
  margin-top: 8px;
}

.filename-input :deep(.el-input-group__append) {
  background-color: #f1f5f9;
  color: #475569;
  font-weight: 500;
}

.file-extension {
  color: #7a9ce3;
  font-weight: 600;
  min-width: 60px;
  display: inline-block;
}

/* 导出状态 */
.export-status {
  margin-top: auto;
}

.export-progress {
  margin-top: 12px;
}

/* 适配 */
@media (max-width: 992px) {
  .export-dialog-content {
    flex-direction: column;
    height: auto;
  }
  
  .left-panel {
    flex: 0 0 300px;
    border-right: none;
    border-bottom: 1px solid #e2e8f0;
  }
  
  .right-panel {
    flex: 1;
    overflow-y: visible;
  }
  
  .export-dialog-layout :deep(.el-dialog) {
    width: 90% !important;
    max-width: 600px;
  }
}

@media (max-width: 576px) {
  .format-grid {
    grid-template-columns: 1fr;
  }
  
  .preview-section {
    padding: 16px;
  }
  
  .right-panel {
    padding: 16px;
  }
}
</style>