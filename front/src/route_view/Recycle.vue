<template>
  <div class="recycle-bin-page">
    <!-- 头部区域 -->
    <header class="file-space-header">
      <div class="header-gradient"></div>
      <div class="header-content">
        <div class="header-left">
          <h1 class="page-title">回收站</h1>
          <p class="page-subtitle">管理已删除的目录和文档</p>
        </div>
      </div>
    </header>

    <div class="recycle-bin-container">
      <!-- 左侧筛选侧边栏 -->
      <aside class="sidebar">
        <div class="sidebar-section">
          <div class="section-title">筛选</div>
          <el-menu
            :default-active="activeFilter"
            class="category-menu"
            @select="handleFilterSelect"
          >
            <el-menu-item index="all">
              <template #title>
                <el-icon><Menu /></el-icon>
                <span>全部内容</span>
                <span class="itemcoin-count" :style="{opacity: count.document_size + count.directory_size > 0 ? 1 : 0}">
                    {{ count.document_size + count.directory_size }}
                </span>
              </template>
            </el-menu-item>
            <el-menu-item index="document">
              <template #title>
                <el-icon><Document /></el-icon>
                <span>文档</span>
                <span class="itemcoin-count" :style="{opacity: count.document_size > 0 ? 1 : 0}">
                    {{ count.document_size }}
                </span>
              </template>
            </el-menu-item>
            <el-menu-item index="directory">
              <template #title>
                <el-icon><Folder /></el-icon>
                <span>目录</span>
                <span class="itemcoin-count" :style="{opacity: count.directory_size > 0 ? 1 : 0}">
                    {{ count.directory_size }}
                </span>
              </template>
            </el-menu-item>
          </el-menu>
        </div>

        <div class="sidebar-section">
          <div class="section-title">删除时间</div>
          <div class="time-filters">
            <div 
              v-for="timeFilter in timeFilters" 
              :key="timeFilter.value"
              class="time-filter-item"
              :class="{ active: activeTimeFilter === timeFilter.value }"
              @click="activeTimeFilter = timeFilter.value"
            >
              <span class="filter-name">{{ timeFilter.label }}</span>
            </div>
          </div>
        </div>

        <div class="sidebar-section back-section">
          <el-button 
            class="back-btn"
            @click="goBackToFileSpace"
          >
            <template #icon>
              <el-icon><ArrowLeft /></el-icon>
            </template>
            返回文件空间
          </el-button>
        </div>
      </aside>

      <!-- 右侧主内容区 -->
      <main class="main-content">
        <!-- 搜索和状态栏 -->
        <div class="toolbar">
          <div class="search-bar">
            <el-input
              v-model="searchQuery"
              placeholder="搜索已删除的内容..."
              :prefix-icon="Search"
              clearable
            />
          </div>
          <div class="toolbar-info">
            <span class="item-count">
              共 {{ filteredItems.length }} 个项目
              <span v-if="selectedItems.length > 0">
                (已选择 {{ selectedItems.length }} 个)
              </span>
            </span>
          </div>
        </div>

        <!-- 回收站内容区域 -->
        <div class="recycle-content">
          <!-- 空状态 -->
          <div v-if="filteredItems.length === 0" class="empty-state">
            <div class="empty-icon">
              <el-icon :size="80" color="#cbd5e1"><Delete /></el-icon>
            </div>
            <div class="empty-text">
              <h3>回收站为空</h3>
              <p>已删除的项目将显示在这里</p>
            </div>
            <el-button type="primary" @click="goBackToFileSpace">
              返回文件空间
            </el-button>
          </div>

          <!-- 回收项目列表 -->
          <div v-else class="recycle-list">
            <el-table 
              :data="filteredItems" 
              style="width: 100%"
              @selection-change="handleSelectionChange"
            >
              <el-table-column type="selection" width="55" />
              <el-table-column label="名称" min-width="300">
                <template #default="{ row }">
                  <div class="item-name-cell">
                    <div class="item-icon">
                      <el-icon v-if="row.type === 'document'" color="#94a3b8">
                        <Document />
                      </el-icon>
                      <el-icon v-else color="#94a3b8">
                        <Folder />
                      </el-icon>
                    </div>
                    <div class="item-name-content">
                      <div class="name">{{ row.name }}</div>
                    </div>
                  </div>
                </template>
              </el-table-column>
              <el-table-column prop="type" label="类型" width="100">
                <template #default="{ row }">
                  <el-tag 
                    :type="row.type === 'document' ? 'primary' : 'info'"
                    size="small"
                  >
                    {{ row.type === 'document' ? '文档' : '目录' }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column align="center" prop="update_date" label="删除时间" width="180">
                <template #default="{ row }">
                  {{ FormatUtil.formatTime(row.update_date) }}
                </template>
              </el-table-column>
              <el-table-column align="center" prop="size" label="大小" width="120">
                <template #default="{ row }">
                  {{ row.type === 'document' ? FormatUtil.formatMemorySize(row.size) : `${row.size}` }}
                </template>
              </el-table-column>
              <el-table-column label="操作" width="180" fixed="right">
                <template #default="{ row }">
                  <el-button-group>
                    <el-button 
                      size="small" 
                      type="primary" 
                      plain
                      @click="restoreItem(row)"
                      :loading="row.restoring"
                    >
                      还原
                    </el-button>
                    <el-button 
                      size="small" 
                      type="danger" 
                      plain
                      @click="deletePermanently(row)"
                      :loading="row.deleting"
                    >
                      彻底删除
                    </el-button>
                  </el-button-group>
                </template>
              </el-table-column>
            </el-table>
          </div>
        </div>

        <!-- 批量操作栏 -->
         <BatchActionsBar
          :visible="batchConfig.visible"
          :title="batchConfig.title"
          :buttonConfigs="batchButtonConfigs"
         />
      </main>
    </div>

    <!-- 确认删除对话框 -->
    <el-dialog
      v-model="deleteConfirm.visible"
      title="确认彻底删除"
      width="400px"
      :close-on-click-modal="false"
    >
      <div class="delete-confirm-content">
        <el-icon color="#f56c6c" :size="24">
          <Warning />
        </el-icon>
        <div class="confirm-text">
          <p>确定要彻底删除{{ deleteConfirm.isBatch ? '选中的项目' :  `【${deleteConfirm.item?.name}】`}}吗？</p>
          <p class="warning-text">此操作不可恢复，请谨慎操作！</p>
        </div>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="deleteConfirm.visible = false">取消</el-button>
          <el-button 
            type="danger" 
            @click="confirmDelete"
            :loading="deleteConfirm.loading"
          >
            确定删除
          </el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { 
  Delete, Refresh, Menu, Document, Folder, 
  Search, ArrowLeft, Warning
} from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { IResource } from '@/check/types'
import { ResourceRequest } from '@/axios/request'
import type { IBatchOper } from '@/axios/types'
import { FormatUtil } from '@/utils/generalUtil'
import { HintUtil } from '@/utils/hintUtil'
import type { ButtonConfig } from '@/general/BatchActionsBar.vue'
import { vi } from 'element-plus/es/locales.mjs'

const router = useRouter()

// 定义回收站项目类型
interface RecycleItem {
  id: number
  name: string
  type: 'document' | 'directory'
  update_date: string
  size?: number
}

// 数据管理
const resource = reactive<IResource>({  //原始资源数据
  documents_list: [],
  document_list: [],
  size: 0,
});
const recycleItems = ref<RecycleItem[]>([]);  //原始项目数组
const count = reactive({  //数量标签
  document_size: 0,
  directory_size: 0,
})
const selectedItems = ref<RecycleItem[]>([]);  //选中项目数组
const searchQuery = ref('');
const activeFilter = ref('all');
const activeTimeFilter = ref('all');
const batchDeleting = ref(false);
const batchRestoring = ref(false);
const batchConfig = {
  title: computed(() => {
    return `已选择 ${selectedItems.value.length} 个项目`;
  }),
  visible: ref<boolean>(false)
}
const batchButtonConfigs: ButtonConfig[] = [
  {
    text: '批量还原',
    type: 'primary',
    plain: true,
    loading: batchRestoring.value,
    handler: handleBatchRestore,
  },
  {
    text: '批量删除',
    type: 'danger',
    plain: true,
    loading: batchDeleting.value,
    handler: handleBatchDelete,
  },
  {
    text: '取消',
    plain: true,
    size: 'default',
    handler: ()=>{batchConfig.visible.value = false}
  },
];

//加载文档数据
function loadDocuments(){
  //先清空数组
  recycleItems.value.length = 0;
  count.document_size = 0;
  count.directory_size = 0;

  resource.documents_list.forEach((item)=>{
    item.directory.count = item.document_list.length;
    recycleItems.value.push({
        id: item.directory.directory_id,
        name: item.directory.name,
        type: 'directory',
        update_date: item.directory.update_date,
        size: item.directory.count,
    });
    count.directory_size++;  //统计目录数量
  });
  resource.document_list.forEach(doc => {
    recycleItems.value.push({
        id: doc.document_id,
        name: doc.name,
        type: 'document',
        update_date: doc.update_date,
        size: doc.size,
    });
    count.document_size++;  //统计文档数量
  });
}

//加载所有资源
async function loadData(){
  HintUtil.showLoading();
  try{
    const res = await ResourceRequest.getResource(true);
    if(res.code === 1){
      Object.assign(resource, res.data);
      loadDocuments();
    }else{
      console.error(res.msg);
      ElMessage.error(res.context);
    }
  }catch(error){
    console.error(error);
    ElMessage.error('加载文件数据失败');
  }finally{
    HintUtil.closeLoading();
  }
}

//挂载钩子
onMounted(() => {
  loadData();
});

// 确认删除对话框
const deleteConfirm = reactive({
  visible: false,  //是否显示
  loading: false,  //是否删除中
  item: null as RecycleItem | null,  //待删除项目
  isBatch: false  //是否批量删除
})

// 时间筛选选项
const timeFilters = [
  { label: '全部', value: 'all' },
  { label: '最近7天', value: '7days' },
  { label: '最近30天', value: '30days' },
  { label: '更早', value: 'older' }
]

// 筛选后的项目
const filteredItems = computed(() => {
  let result = [...recycleItems.value]
  
  // 类型筛选
  if (activeFilter.value !== 'all') {
    result = result.filter(item => item.type === activeFilter.value)
  }
  
  // 时间筛选
  if (activeTimeFilter.value !== 'all') {
    const now = new Date()
    result = result.filter(item => {
      const deletedDate = new Date(item.update_date)
      const diffDays = Math.floor((now.getTime() - deletedDate.getTime()) / (1000 * 60 * 60 * 24))
      
      switch (activeTimeFilter.value) {
        case '7days':
          return diffDays <= 7
        case '30days':
          return diffDays <= 30
        case 'older':
          return diffDays > 30
        default:
          return true
      }
    })
  }
  
  // 搜索筛选
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    result = result.filter(item => 
      item.name.toLowerCase().includes(query)
    )
  }
  
  return result
})

// 处理文件类型筛选变更
const handleFilterSelect = (index: string) => {
  activeFilter.value = index
}

// 处理表格选中项目变更
const handleSelectionChange = (items: RecycleItem[]) => {
  selectedItems.value = items
  batchConfig.visible.value = items.length > 0;
}

// 还原单个项目
const restoreItem = async (item: RecycleItem) => {
  try {
    // 调用恢复API
    const res = await ResourceRequest.recoverById(item.id, item.type === 'document')
    if(res.code === 1){
        loadData();
        ElMessage.success(`"${item.name}" 已还原`)
    }else{
        console.error(res.msg);
        ElMessage.error(res.context);
    }
  } catch (error) {
    console.error('还原失败:', error)
    ElMessage.error('还原失败')
  } finally {

  }
}

// 彻底删除单个项目（打开对话框）
const deletePermanently = (item: RecycleItem) => {
  deleteConfirm.visible = true
  deleteConfirm.item = item
  deleteConfirm.isBatch = false
}

// 提交批量还原
async function handleBatchRestore() {
  try {
    batchRestoring.value = true;

    let res;
    if(selectedItems.value.length === recycleItems.value.length){  //选中全部
      res = await ResourceRequest.recoverByUserId();
    }else{  //选中部分
      const ids: IBatchOper = {
        directory_id_list: [],
        document_id_list: []
      };
      selectedItems.value.forEach(item => {
        if(item.type === 'document'){
          ids.document_id_list?.push(item.id);
        }else{
          ids.directory_id_list?.push(item.id);
        }
      });
      res = await ResourceRequest.recoverByIds(ids);
    }
    if(res.code === 1){
        loadData();
        ElMessage.success(`已成功还原`)
    }else{
        console.error(res.msg);
        ElMessage.error(res.context);
    }
  } catch (error) {
    console.error('批量还原失败:', error)
    ElMessage.error('批量还原失败')
  } finally {
    batchRestoring.value = false
  }
}

// 批量删除
async function handleBatchDelete() {
  deleteConfirm.visible = true
  deleteConfirm.item = null
  deleteConfirm.isBatch = true
}

// 提交删除
const confirmDelete = async () => {
  try {
    deleteConfirm.loading = true
    
    if (deleteConfirm.isBatch) {
      let res;
      if(selectedItems.value.length === recycleItems.value.length){  //选中全部
        res = await ResourceRequest.delEntireByUserId();
      }else{  //选中部分
        const ids: IBatchOper = {
          directory_id_list: [],
          document_id_list: []
        };
        selectedItems.value.forEach(item => {
          if(item.type === 'document'){
            ids.document_id_list?.push(item.id);
          }else{
            ids.directory_id_list?.push(item.id);
          }
        });
        res = await ResourceRequest.delEntireByIds(ids);
      }
      if(res.code === 1){
          loadData();
          ElMessage.success(`已成功删除`)
      }else{
          console.error(res.msg);
          ElMessage.error(res.context);
      }
    } else {
      const item = deleteConfirm.item!
      const res = await ResourceRequest.delById(item.id, item.type === 'document');
      if(res.code === 1){
          loadData();
          ElMessage.success(`"${item.name}" 已彻底删除`)
      }else{
          console.error(res.msg);
          ElMessage.error(res.context);
      }
    }
    deleteConfirm.visible = false
  } catch (error) {
    console.error('删除失败:', error)
    ElMessage.error('删除失败')
  } finally {
    deleteConfirm.loading = false
  }
}

// 返回文件空间
const goBackToFileSpace = () => {
  router.push('/profile')
}

</script>

<style scoped>
.recycle-bin-page {
    box-sizing: border-box;
    min-height: 100vh;
    background: #f8fafc;
}

/* 头部样式 */
.file-space-header {
  position: relative;
  height: 180px;
  overflow: hidden;
}

.header-gradient {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, #f87171 0%, #fb923c 50%, #fbbf24 100%);
  transform: skewY(-3deg);
  transform-origin: 0;
  margin-top: -30px;
}

.header-content {
  position: relative;
  z-index: 1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 60px 40px 30px;
  color: white;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.header-left {
  flex: 1;
}

.page-title {
  font-size: 2.2rem;
  font-weight: 700;
  margin-bottom: 8px;
}

.page-subtitle {
  font-size: 1rem;
  opacity: 0.9;
}

.header-right {
  display: flex;
  gap: 12px;
}

/* 主容器 */
.recycle-bin-container {
  display: grid;
  grid-template-columns: 280px 1fr;
  min-height: calc(100vh - 180px);
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 20px 40px;
  gap: 24px;
}

/* 侧边栏样式 */
.sidebar {
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  padding: 20px;
  height: fit-content;
  position: sticky;
  top: 20px;
}

.sidebar-section {
  margin-bottom: 24px;
}

.sidebar-section:last-child {
  margin-bottom: 0;
}

.section-title {
  font-size: 14px;
  font-weight: 600;
  color: #64748b;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid #e2e8f0;
}

/* 分类菜单 */
.category-menu {
  border: none;
}

:deep(.category-menu .el-menu-item) {
  height: 44px;
  margin: 2px 0;
  border-radius: 6px;
  color: #475569;
  display: flex;
  justify-content: space-between;
}

:deep(.category-menu .el-menu-item:hover) {
  background: #f1f5f9;
}

:deep(.category-menu .el-menu-item.is-active) {
  background: linear-gradient(135deg, #f87171, #fb923c);
  color: white;
}

/* 时间筛选 */
.time-filters {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.time-filter-item {
  padding: 10px 12px;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 14px;
  color: #475569;
}

.time-filter-item:hover {
  background: #f1f5f9;
}

.time-filter-item.active {
  background: #fef2f2;
  color: #dc2626;
  font-weight: 500;
}

.filter-name {
  display: block;
}

/* 返回按钮 */
.back-section {
  border-top: 1px solid #e2e8f0;
  padding-top: 20px;
}

.back-btn {
  width: 100%;
}

/* 主内容区 */
.main-content {
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    gap: 20px;
}

/* 工具栏 */
.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: white;
  padding: 16px 20px;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
}

.search-bar {
  flex: 1;
  max-width: 400px;
}

.toolbar-info {
  margin-left: 20px;
}

.item-count {
  font-size: 14px;
  color: #64748b;
}

/* 回收站内容区域 */
.recycle-content {
  flex: 1;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  overflow: hidden;
}

/* 项目列表 */
.recycle-list {
  padding: 4px;
}

.item-name-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.item-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 8px;
  background: #f8fafc;
}

.item-name-content {
  flex: 1;
}

.item-name-content .name {
  font-weight: 500;
  color: #1e293b;
}

.item-name-content .original-path {
  font-size: 12px;
  color: #94a3b8;
  margin-top: 2px;
}

.itemcoin-count {
    height: 15px;
    line-height: 15px;
    font-size: 12px;
    color: #e6e9ee;
    background: #ec6941;
    padding: 2px 8px;
    border-radius: 10px;
}

/* 空状态 */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px 20px;
  text-align: center;
}

.empty-icon {
  margin-bottom: 20px;
  opacity: 0.6;
}

.empty-text {
  text-align: center;
  margin-bottom: 24px;
}

.empty-text h3 {
  font-size: 1.5rem;
  color: #1e293b;
  margin-bottom: 8px;
}

.empty-text p {
  color: #64748b;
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

.batch-buttons {
  display: flex;
  gap: 8px;
}

/* 确认删除对话框内容 */
.delete-confirm-content {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 8px 0;
}

.confirm-text {
  flex: 1;
}

.confirm-text p {
  margin: 0;
  color: #1e293b;
}

.warning-text {
  color: #dc2626 !important;
  font-weight: 500;
  margin-top: 8px !important;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .recycle-bin-container {
    grid-template-columns: 1fr;
    gap: 16px;
  }
  
  .sidebar {
    position: static;
  }
}

@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    align-items: flex-start;
    gap: 20px;
    padding: 40px 20px 20px;
  }
  
  .header-right {
    width: 100%;
    flex-direction: column;
  }
  
  .toolbar {
    flex-direction: column;
    gap: 12px;
    align-items: stretch;
  }
  
  .search-bar {
    max-width: none;
  }
}

@media (max-width: 480px) {
  
  .batch-buttons {
    width: 100%;
    justify-content: center;
  }
}
</style>