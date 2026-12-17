<template>
  <div class="file-space-page">
    <!-- 头部区域 -->
    <header class="file-space-header">
      <div class="header-gradient"></div>
      <div class="header-content">
        <div class="header-left">
          <h1 class="page-title">我的文件空间</h1>
          <p class="page-subtitle">管理您的所有绘图项目和资源</p>
        </div>
      </div>
    </header>

    <div class="file-space-container">
      <!-- 左侧导航侧边栏 -->
      <aside class="sidebar">
        <div class="sidebar-section">
          <div class="section-title">文件操作</div>
          <div class="action-buttons">
            <el-button 
              type="primary" 
              class="new-file-btn"
              @click="createNewFile"
            >
              <template #icon>
                <el-icon><Plus /></el-icon>
              </template>
              新建文件
            </el-button>
            <el-button 
              type="info" 
              plain 
              class="upload-btn"
              @click="handleUploadClick"
            >
              <template #icon>
                <el-icon><Upload /></el-icon>
              </template>
              导入文件
            </el-button>
            <input 
              type="file" 
              ref="fileInputRef"
              multiple
              @change="handleFileUpload"
              class="file-input"
            />
          </div>
        </div>

        <div class="sidebar-section">
          <div class="section-title">文件分类</div>
          <div 
            class="directory-item"
            :class="{ active: nowFiltrate === FiltrateType.Lately }"
            @click="cutFiltrate(FiltrateType.Lately)"
          >
            <div class="directory-icon">
              <component :is=Clock />
            </div>
            <span class="directory-name">最近文档</span>
          </div>
          <div 
            class="directory-item"
            :class="{ active: nowFiltrate === FiltrateType.Collection }"
            @click="cutFiltrate(FiltrateType.Collection)"
          >
            <div class="directory-icon">
              <component :is=Star />
            </div>
            <span class="directory-name">收藏文档</span>
          </div>
          <div 
            class="directory-item"
            :class="{ active: nowFiltrate === FiltrateType.Cooperation }"
            @click="cutFiltrate(FiltrateType.Cooperation)"
          >
            <div class="directory-icon">
              <component :is=Share />
            </div>
            <span class="directory-name">协作文档</span>
          </div>
        </div>

        <div class="sidebar-section">
          <div class="section-title">我的文档</div>
          <div class="file-type-filters">
            <div 
              class="directory-item" 
              
              :class="{ active: nowDir === 0 }"
              @click="nowDir = 0"
              >
              <div class="directory-icon">
                <component :is=Menu />
              </div>
              <span class="directory-name" style="font-weight: bold;">全部文档</span>
              <span class="directory-count">{{resource.size}}</span>
            </div>
            <div 
              v-for="dir in directorys" 
              :key="dir.name"
              class="directory-item"
              :class="{ active: nowDir === dir.directory_id }"
              @click="nowDir = dir.directory_id"
            >
              <div class="directory-icon">
                <component :is=Folder />
              </div>
              <span class="directory-name">{{ dir.name }}</span>
              <span class="directory-count">{{ dir.count }}</span>
              <div class="file-actions">
                <el-dropdown @command="handleDirectoryCommand">
                  <el-icon class="more-btn"><MoreFilled /></el-icon>
                  <template #dropdown>
                    <el-dropdown-menu>
                      <el-dropdown-item :command="{command: CommandType.Rename, item: dir}">重命名</el-dropdown-item>
                      <el-dropdown-item :command="{command: CommandType.Delete, item: dir}" divided>移到回收站</el-dropdown-item>
                    </el-dropdown-menu>
                  </template>
                </el-dropdown>
              </div>
            </div>
            <div 
              class="directory-item"
              @click="handleCreateDirectory"
            >
              <span class="directory-name"><el-icon><Plus /></el-icon> 新建目录</span>
            </div>
          </div>
        </div>

        <div class="sidebar-section recycle-bin">
          <div class="recycle-bin-content" @click="goRecycleBin">
            <el-icon><Delete /></el-icon>
            <span>回收站</span>
          </div>
        </div>

        <div class="sidebar-home-row">
          <el-button
            class="back-home-btn"
            plain
            native-type="button"
            @click="goToHome"
          >
            <template #icon>
              <el-icon><House /></el-icon>
            </template>
            返回首页
          </el-button>
        </div>
      </aside>

      <!-- 右侧主内容区 -->
      <main class="main-content">
        <!-- 搜索和筛选栏 -->
        <div class="toolbar">
          <div class="search-bar">
            <el-input
              v-model="searchQuery"
              placeholder="搜索文件、文件夹..."
              :prefix-icon="Search"
              clearable
            />
          </div>
          <div class="toolbar-actions">
            <el-dropdown @command="handleSortCommand">
              <el-button plain>
                <el-icon><Sort /></el-icon>
                排序方式
                <el-icon class="el-icon--right"><ArrowDown /></el-icon>
              </el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item :command="sortByType.TimeAsc">最近修改</el-dropdown-item>
                  <el-dropdown-item :command="sortByType.TimeDesc">最早修改</el-dropdown-item>
                  <el-dropdown-item :command="sortByType.NameAsc">名称 (A-Z)</el-dropdown-item>
                  <el-dropdown-item :command="sortByType.NameDesc">名称 (Z-A)</el-dropdown-item>
                  <el-dropdown-item :command="sortByType.SizeAsc">文件大小(小-大)</el-dropdown-item>
                  <el-dropdown-item :command="sortByType.SizeDesc">文件大小(大-小)</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
            <el-dropdown @command="handleViewCommand">
              <el-button plain>
                <el-icon><Grid /></el-icon>
                视图
              </el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item :command="ViewModeType.Grid">
                    <el-icon><Grid /></el-icon>网格视图
                  </el-dropdown-item>
                  <el-dropdown-item :command="ViewModeType.List">
                    <el-icon><List /></el-icon>列表视图
                  </el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </div>

        <!-- 文件展示区域 -->
        <div class="file-display-area">

          <!-- 空状态 -->
          <div v-if="filteredFiles.length === 0" class="empty-state">
            <div class="empty-icon">
              <el-icon :size="80" color="#cbd5e1"><FolderOpened /></el-icon>
            </div>
            <div class="empty-text">
              <h3>暂无文件</h3>
              <p>点击下方按钮创建您的第一个绘图项目</p>
            </div>
            <el-button type="primary" @click="createNewFile">
              开始创作
            </el-button>
          </div>

          <!-- 网格视图 -->
          <div v-else-if="viewMode === ViewModeType.Grid" class="file-grid">
            <div 
              v-for="item in filteredFiles" 
              :key="item.document_id"
              class="file-card"
            >
              <div class="file-card-header">
                <div class="file-type-badge">
                  <component :is="Grid" />
                </div>
                <div class="file-actions">
                  <el-dropdown @command="handleDocumentCommand">
                    <el-icon class="more-btn"><MoreFilled /></el-icon>
                    <template #dropdown>
                      <el-dropdown-menu>
                        <el-dropdown-item :command="{command: CommandType.Open, item}">打开</el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Rename, item}">重命名</el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Favorite, item}" divided>
                          {{ item.is_collection ? '取消收藏' : '收藏' }}
                        </el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Share, item}">
                          {{ item.is_cooperation ? '取消协作' : '设为协作' }}
                        </el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Move, item}">移动到...</el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Download, item}">导出</el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Delete, item}" divided>移到回收站</el-dropdown-item>
                      </el-dropdown-menu>
                    </template>
                  </el-dropdown>
                </div>
              </div>
              <div class="file-preview">
                <div class="thumbnail-placeholder">
                  <component :is="Grid" :size="48" @click="openFile(item)" />
                </div>
                <div class="file-favorite" v-if="item.is_collection">
                  <el-icon color="#fbbf24"><StarFilled /></el-icon>
                </div>
              </div>
              <div class="file-info">
                <div class="file-name" :title="item.name">{{ item.name }}</div>
                <div class="file-meta">
                  <span class="file-title">
                    {{ FormatUtil.formatMemorySize(item.size) }}
                    <div class="mimi-icon" style="color: #7a9ce3;" v-if="item.is_cooperation">
                      <component :is=Share />
                    </div>
                  </span>
                  <span class="file-title">{{ FormatUtil.formatTime(item.update_date) }}</span>
                </div>
              </div>
            </div>
            
            <!-- 新建文件卡片 -->
            <div class="file-card new-file-card" @click="createNewFile">
              <div class="new-file-content">
                <el-icon :size="48" color="#7a9ce3"><Plus /></el-icon>
                <div class="new-file-text">新建文件</div>
              </div>
            </div>
          </div>

          <!-- 列表视图 -->
          <div v-else class="file-table">
            <el-table 
              :data="filteredFiles" 
              style="width: 100%"
              @row-dblclick="openFile"
              @selection-change="handleSelectionChange"
            >
              <el-table-column type="selection" width="55" />
              <el-table-column label="名称" min-width="100">
                <template #default="{ row }">
                  <div class="file-name-cell">
                    <div class="file-icon">
                      <component :is="Grid" />
                    </div>
                    <div class="file-name-content">
                      <div class="name">{{ row.name }}</div>
                      <div class="desc" v-if="row.title">{{ row.title }}</div>
                    </div>
                    <el-icon :style="{opacity: row.is_cooperation ? 1 : 0}" color="#7a9ce3" class="favorite-icon">
                      <Share />
                    </el-icon>
                    <el-icon :style="{opacity: row.is_collection ? 1 : 0}" color="#fbbf24" class="favorite-icon">
                      <StarFilled />
                    </el-icon>
                  </div>
                </template>
              </el-table-column>
              <el-table-column align="center" prop="updatedAt" label="修改时间" width="180">
                <template #default="{ row }">
                  {{ FormatUtil.formatTime(row.update_date) }}
                </template>
              </el-table-column>
              <el-table-column align="center" prop="size" label="大小" width="120">
                <template #default="{ row }">
                  {{ FormatUtil.formatMemorySize(row.size) }}
                </template>
              </el-table-column>
              <el-table-column align="center" label="操作" width="120" fixed="right">
                <template #default="{ row }">
                  <el-button-group>
                    <el-button size="small" @click.stop="openFile(row)">打开</el-button>
                    <el-dropdown @command="handleDocumentCommand">
                      <el-button size="small">
                        <el-icon><MoreFilled /></el-icon>
                      </el-button>
                      <template #dropdown>
                        <el-dropdown-menu>
                          <el-dropdown-item :command="{command: CommandType.Rename, item:row}">重命名</el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Favorite, item:row}" divided>
                          {{ row.is_collection ? '取消收藏' : '收藏' }}
                        </el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Share, item:row}">
                          {{ row.is_cooperation ? '取消协作' : '设为协作' }}
                        </el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Move, item:row}">移动到...</el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Download, item:row}">导出</el-dropdown-item>
                        <el-dropdown-item :command="{command: CommandType.Delete, item:row}" divided>移到回收站</el-dropdown-item>
                        </el-dropdown-menu>
                      </template>
                    </el-dropdown>
                  </el-button-group>
                </template>
              </el-table-column>
            </el-table>
          </div>
        </div>

        <!-- 会员推广卡片 -->
        <div class="promotion-card" v-if="userStore.userInfo.user_rank===0">
          <div class="promotion-content">
            <div class="promotion-text">
              <h3>升级会员，解锁更多功能</h3>
              <p>享受更大的存储空间、更多模板和高级导出功能</p>
            </div>
            <el-button type="warning" class="upgrade-btn">
              立即升级
            </el-button>
          </div>
        </div>
      </main>
    </div>

    <!-- 批量操作栏 -->
    <BatchActionsBar
    :visible="batchConfig.visible"
    :title="batchConfig.title"
    :buttonConfigs="batchButtonConfigs"
    />

    <!--移动目录对话框-->
    <SelectDialog
      :visible="moveDirDialog.visible"
      v-model="moveDirDialog.selecteValue.value"
      title="文档移动"
      placeholder="请选择目录"
      :options="moveDirDialog.selectOptions.value"
      @submit="confirmMove"
    />

    <!-- 新建目录对话框 -->
    <InputDialog
      :visible="createDirDialog.visible"
      v-model="createDirDialog.name.value"
      title="新建目录"
      placeholder="请输入目录名称"
      @submit="confirmCreateDirectory"
    />

    <!-- 重命名对话框 -->
     <InputDialog
      :visible="renameDialog.visible"
      v-model="renameDialog.name.value"
      title="重命名"
      placeholder="请输入"
      @submit="confirmRename"
    />
    
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/userStore'
import { 
  Plus, Upload, Folder, Clock, Star, Share, Delete,
  Search, Sort, ArrowDown, Grid, List, MoreFilled,
  StarFilled, FolderOpened, Menu, House
} from '@element-plus/icons-vue'
import { ElLoading, ElMessage, ElMessageBox } from 'element-plus'
import { DirectoryRequest, DocumentRequest, ResourceRequest } from '@/axios/request'
import type { IDirectory, IDocument, IResource } from '@/check/types'
import { FormatUtil } from '@/utils/generalUtil'
import { HintUtil } from '@/utils/hintUtil'
import type { ButtonConfig } from '@/general/BatchActionsBar.vue'
import type { IResult } from '@/axios/types'

const router = useRouter();
const userStore = useUserStore();

function goToHome(): void {
  console.log("点击");
  
  router.push({ name: 'home' });
}

const fileInputRef = ref<HTMLInputElement>();

//筛选类型
enum FiltrateType {  
  ALl,
  Lately,
  Collection,
  Cooperation
}
//视图类型
enum ViewModeType {  
  Grid,  //网格视图
  List  //列表视图
};
//排序类型
enum sortByType {  
  TimeDesc,  //按修改时间降序
  TimeAsc,  //按修改时间升序
  NameAsc,  //按名称升序
  NameDesc,  //按名称降序
  SizeDesc,  //按大小降序
  SizeAsc,  //按大小升序
}
//命令类型
enum CommandType {  
  Open,
  Rename,
  Favorite,
  Share,
  Download,
  Move,
  Delete,
}

const resource = reactive<IResource>({
  documents_list: [],
  document_list: [],
  size: 0,
});
const documents = ref<IDocument[]>([]);  //原始文档数组
const directorys = ref<IDirectory[]>([]);  //原始目录数组
const selectedIds = ref<number[]>([]);  //选中项目id数组
const searchQuery = ref('');  // 搜索和筛选状态
const nowFiltrate = ref(FiltrateType.ALl);  //筛选类型
const nowDir = ref(0);  //当前目录ID
const viewMode = ref<ViewModeType>(ViewModeType.Grid);  //默认网格视图
const sortBy = ref<sortByType>(sortByType.TimeDesc);  //默认按时间降序
const batchConfig = {  //批量操作栏配置
  title: computed(() => {
    return `已选择 ${selectedIds.value.length} 个项目`;
  }),
  visible: ref<boolean>(false)  //开关
};
const batchCollecting = ref<boolean>(false);
const batchCooperating = ref<boolean>(false);
const batchMoveing = ref<boolean>(false);
const batchRecycleing = ref<boolean>(false);

const batchButtonConfigs: ButtonConfig[] = [  //批量操作按钮配置
  {
    text: '收藏',
    type: 'primary',
    plain: true,
    loading: batchCollecting.value,
    handler: handleBatchCollect,
  },
  {
    text: '协作',
    type: 'primary',
    plain: true,
    loading: batchCooperating.value,
    handler: handleBatchCooperate,
  },
  {
    text: '移动',
    type: 'primary',
    plain: true,
    loading: batchMoveing.value,
    handler: handleBatchMove,
  },
  {
    text: '回收',
    type: 'danger',
    plain: true,
    loading: batchRecycleing.value,
    handler: handleBatchRecycle,
  },
  {
    text: '取消',
    plain: true,
    size: 'default',
    handler: ()=>{batchConfig.visible.value = false}
  },
];
const renameDialog = {  //重命名对话框
  visible: ref<boolean>(false),  //开关
  isDocument: true,  //是否为文档
  id: 0,  //当前选中文档/目录ID
  name: ref<string>('')  //当前选中文档/目录名称
};
const createDirDialog = {  // 创建目录对话框
  visible: ref<boolean>(false),  //开关
  name: ref<string>('')  //目录名称
};
const moveDirDialog = {  // 移动目录对话框
  visible: ref<boolean>(false),  //开关
  isBatch: false,  //是否为批量操作
  selectOptions: computed(()=>{
    return directorys.value.map(item=>({
      label: item.name,
      value: item.directory_id
    }));
  }),  //目录选项列表
  document_id: 0,  //当前选中文档ID
  selecteValue: ref<number|null>(null),  //默认选中目录ID
};

//加载文档数据
function loadDocuments(){
  //先还原初始状态
  documents.value.length = 0;
  directorys.value.length = 0;

  resource.documents_list.forEach((item)=>{
    item.directory.count = item.document_list.length;
    directorys.value.push(item.directory);
    item.document_list.forEach(doc => {
      documents.value.push(doc);
    });
  });
  resource.document_list.forEach(doc => {
    documents.value.push(doc);
  });
}

//加载所有资源
async function loadData(){
  // 1. 创建并开启全局加载
  HintUtil.showLoading();
  try{
    const res = await ResourceRequest.getResource();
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
    // 3. 关闭全局加载
    HintUtil.closeLoading();
  }
}

//挂载钩子
onMounted(() => {
  loadData();
});

// 根据条件过滤（计算属性）
const filteredFiles = computed(() => {
  let result = [...documents.value];

  // 1.目录过滤
  if (nowDir.value) {
    result = result.filter(item => item.directory_id === nowDir.value);
  }

  // 2.筛选过滤
  switch (nowFiltrate.value) {
    case FiltrateType.ALl:
      break
    case FiltrateType.Lately:
      result = result.filter(item =>{
        const diffDays = Math.floor((new Date().getTime() - new Date(item.update_date).getTime()) / (1000 * 60 * 60 * 24));
        return diffDays <= 3;
      })
      break
    case FiltrateType.Collection:
      result = result.filter(item => item.is_collection)
      break
    case FiltrateType.Cooperation:
      result = result.filter(item => item.is_cooperation)
      break
    default:
      break
  }
  
  // 3.搜索过滤
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    result = result.filter(item => 
      item.name.toLowerCase().includes(query)
    )
  }
  
  // 4.排序
  result.sort((a, b) => {
    switch (sortBy.value) {
      case sortByType.TimeDesc:
        return new Date(b.update_date).getTime() - new Date(a.update_date).getTime()
      case sortByType.TimeAsc:
        return new Date(a.update_date).getTime() - new Date(b.update_date).getTime()
      case sortByType.NameAsc:
        return a.name.localeCompare(b.name)
      case sortByType.NameDesc:
        return b.name.localeCompare(a.name)
      case sortByType.SizeDesc:
        return b.size - a.size
      case sortByType.SizeAsc:
        return a.size - b.size
      default:
        return 0
    }
  })
  
  return result
})

const cutFiltrate = (filter: FiltrateType) => {
  if(filter === nowFiltrate.value){
    nowFiltrate.value = FiltrateType.ALl
  }else{
    nowFiltrate.value = filter
  }
}

//排序命令处理
const handleSortCommand = (command: sortByType) => {
  sortBy.value = command
}

//视图命令处理
const handleViewCommand = (command: ViewModeType) => {
  viewMode.value = command
}

//文档命令处理
const handleDocumentCommand = async ({command, item}: {command: CommandType, item: IDocument}) => {
  switch (command) {
    case CommandType.Open:
      openFile(item)
      break
    case CommandType.Rename:
      renameDialog.visible.value = true
      renameDialog.id = item.document_id
      renameDialog.isDocument = true
      renameDialog.name.value = item.name
      break
    case CommandType.Favorite:
      confirmFavorite(item);
      break
    case CommandType.Share:
      confirmShare(item);
      break
    case CommandType.Download:
      ElMessage.success(`导出: ${item.name}`)
      break
    case CommandType.Move:
      moveDirDialog.visible.value = true;
      moveDirDialog.selecteValue.value = item.directory_id==0?null:item.directory_id;
      moveDirDialog.document_id = item.document_id;
      break
    case CommandType.Delete:
      await deleteDocument(item)
      break
  }
}

//目录命令处理
const handleDirectoryCommand = async ({command, item}: {command: CommandType, item: IDirectory}) => {
  switch (command) {
    case CommandType.Rename:
      renameDialog.visible.value = true
      renameDialog.id = item.directory_id
      renameDialog.isDocument = false
      renameDialog.name.value = item.name
      break
    case CommandType.Delete:
      await deleteDirectory(item)
      break
  }
}

//创建新目录处理
const handleCreateDirectory = () => {
  createDirDialog.name.value = '';
  createDirDialog.visible.value = true
}

//创建新文档
const createNewFile = () => {
  router.push('/editor')
}

//触发文件上传
const handleUploadClick = () => {
  fileInputRef.value?.click()
}

//文件上传处理
const handleFileUpload = (event: Event) => {
  const input = event.target as HTMLInputElement
  const filesList = input.files
  
  if (!filesList?.length) return
  
  // 处理上传逻辑
  ElMessage.success(`已选择 ${filesList.length} 个文件`)
  
  // 清空input
  input.value = ''
}

//打开文件（跳转到编辑器页面）
const openFile = (document: IDocument) => {
  router.push({
    name: 'editor',
    state: {
      id: document.document_id
    }
  });
}

//批量收藏
async function handleBatchCollect() {
  batchCollecting.value = true
  try{
    const isAll = selectedIds.value.length === documents.value.length;
    const res = await DocumentRequest.setIsCollection(selectedIds.value, true, isAll);
    if(res.code === 1){
      ElMessage.success('已加入收藏');
      loadData();  //重新加载数据
    }else{
      ElMessage.error(res.context);
    }
  }catch(err){
    console.error(err);
    ElMessage.error('加入收藏失败');
  }finally{
    batchCollecting.value = false
  }
  
}

//批量协作
async function handleBatchCooperate() {
  batchCooperating.value = true
  try{
    const isAll = selectedIds.value.length === documents.value.length;
    const res = await DocumentRequest.setIsCooperation(selectedIds.value, true, isAll);
    if(res.code === 1){
      ElMessage.success('已加入协作');
      loadData();  //重新加载数据
    }else{
      ElMessage.error(res.context);
    }
  }catch(err){
    console.error(err);
    ElMessage.error('加入协作失败');
  }finally{
    batchCooperating.value = false
  }
}
 
//批量移动
async function handleBatchMove() {
  moveDirDialog.visible.value = true;
  moveDirDialog.isBatch = true;
  moveDirDialog.selecteValue.value = null;
}

//批量回收
async function handleBatchRecycle() {
  batchRecycleing.value = true
  try {
    await ElMessageBox.confirm(
      `确定要将选中的 ${selectedIds.value.length} 个文档移到回收站吗？`,
      '确认操作',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    const isAll = selectedIds.value.length === documents.value.length;
    const res = await DocumentRequest.delDocument(selectedIds.value, isAll);
    if(res.code == 1){
      loadData();  //重新加载数据
      ElMessage.success('已批量移到回收站');
    }else{
      ElMessage.error(res.msg);
    }
    
  } catch(err) {
   
  } finally {
    batchRecycleing.value = false;
  }
  
}

//提交重命名
const confirmRename = async () => {
  try{
    const res = await ResourceRequest.renameById(renameDialog.id, renameDialog.name.value, renameDialog.isDocument);
      if(res.code === 1){
        loadData();  //重新加载数据
        ElMessage.success('名称已修改');
      }else{
        ElMessage.error(res.context);
      }
  }catch(err){
    console.error(err);
    ElMessage.error('名称修改失败');
  }
  renameDialog.visible.value = false
}

//提交创建新目录
const confirmCreateDirectory = async () => {
  try{
    const res = await DirectoryRequest.addDirectory(createDirDialog.name.value);
    if(res.code === 1){
      loadData();  //重新加载数据
      ElMessage.success('目录已创建');
    }else{
      ElMessage.error(res.context);
    }
  }catch(err){
    console.error(err);
    ElMessage.error('创建目录失败');
  }
}

//提交移动目录
const confirmMove = async () => {
  try{
    let res:IResult;
    const targetDirId = moveDirDialog.selecteValue.value??0;
    if(moveDirDialog.isBatch){
      const isAll = selectedIds.value.length === documents.value.length;
      res = await DocumentRequest.moveDocment(selectedIds.value, targetDirId, isAll);
    }else{
      res = await DocumentRequest.moveDocment(moveDirDialog.document_id, targetDirId);
    }
    if(res.code === 1){
      loadData();  //重新加载数据
      ElMessage.success('文件已移动');
    }else{
      ElMessage.error(res.context);
    }
  }catch(err){
    console.error(err);
    ElMessage.error('移动文件失败');
  }
}

//提交修改收藏状态
const confirmFavorite = async (document: IDocument) => {
  try{
    const res = await DocumentRequest.setIsCollection(document.document_id, !document.is_collection);
    if(res.code === 1){
      ElMessage.success(!document.is_collection ? '已加入收藏' : '已取消收藏');
      loadData();  //重新加载数据
    }else{
      ElMessage.error(res.context);
    }
  }catch(err){
    console.error(err);
    ElMessage.error('修改收藏状态失败');
  }
}

//提交修改协作状态
const confirmShare = async (document: IDocument) => {
  try{
    const res = await DocumentRequest.setIsCooperation(document.document_id, !document.is_cooperation);
    if(res.code === 1){
      ElMessage.success(!document.is_cooperation ? '已设为协作' : '已取消协作');
      loadData();  //重新加载数据
    }else{
      ElMessage.error(res.context);
    }
  }catch(err){
    console.error(err);
    ElMessage.error('修改协作状态失败');
  }
}

//回收文件
const deleteDocument = async (document: IDocument) => {
  try {
    await ElMessageBox.confirm(
      `确定要将"${document.name}"移到回收站吗？`,
      '确认操作',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    const res = await DocumentRequest.delDocument(document.document_id);
    if(res.code == 1){
      loadData();  //重新加载数据
      ElMessage.success('文件已移到回收站');
    }else{
      ElMessage.error(res.msg);
    }
    
  } catch(err) {
   
  }
}

//回收目录
const deleteDirectory = async (directory: IDirectory) => {
  try {
    await ElMessageBox.confirm(
      `确定要将"${directory.name}"移到回收站吗？`,
      '确认操作',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    );

    
    const res = await DirectoryRequest.deleteDirectory(directory.directory_id);
    if(res.code == 1){
      loadData();  //重新加载数据
      ElMessage.success('目录已移到回收站');
    }else{
      ElMessage.error(res.msg);
    }
    
  } catch(err) {
   
  }
}

//处理选择变化
const handleSelectionChange = (selection: IDocument[]) => {
  selectedIds.value = selection.map(item => item.document_id);
  batchConfig.visible.value = selection.length > 0;
}

//跳转回收站
const goRecycleBin = () => {
  router.push('/recycle')
}


</script>

<style scoped>

.file-space-page {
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
  background: linear-gradient(135deg, #acdb6f 0%, #7a9ce3 50%, #da9550 100%);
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

.storage-progress {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 8px;
  padding: 16px;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.storage-text {
  display: flex;
  justify-content: space-between;
  margin-top: 8px;
  font-size: 14px;
}

.storage-text .used {
  font-weight: 600;
}

.storage-text .total {
  opacity: 0.8;
}

/* 主容器 */
.file-space-container {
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

.sidebar-home-row {
  margin: 0;
  padding-top: 16px;
  border-top: 1px solid #e2e8f0;
}

.back-home-btn {
  width: 100%;
  justify-content: center;
  font-weight: 500;
  color: #475569;
  border-color: #e2e8f0;
  background: rgba(248, 250, 252, 0.95);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
}

.back-home-btn:hover {
  color: #2563eb;
  border-color: #bfdbfe;
  background: #eff6ff;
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

.action-buttons { 
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.new-file-btn {
  background: linear-gradient(135deg, #7a9ce3, #5a8ce0);
  border: none;
  font-weight: 500;
}

.new-file-btn:hover {
  background: linear-gradient(135deg, #6a8cd3, #4a7cd0);
  transform: translateY(-1px);
}

.upload-btn {
    margin-left: 0px;
    width: 100%;
    font-weight: 500;
}

.file-input {
  display: none;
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
}

:deep(.category-menu .el-menu-item:hover) {
  background: #f1f5f9;
}

:deep(.category-menu .el-menu-item.is-active) {
  background: linear-gradient(135deg, #7a9ce3, #5a8ce0);
  color: white;
}

.file-count {
  margin-left: auto;
}

/* 文件类型筛选 */
.file-type-filters {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.directory-item {
  display: flex;
  align-items: center;
  padding: 10px 12px;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.directory-item:hover {
  background: #f1f5f9;
}

.directory-item.active {
  background: #6391e1;
  border: 1px solid #e2e8f0;
}

.directory-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 24px;
  height: 24px;
  margin-right: 10px;
}

.mimi-icon {
  width: 18px;
  height: 18px;
}

.directory-name {
  flex: 1;
  font-size: 14px;
  color: #475569;
}

.directory-count {
  font-size: 12px;
  color: #94a3b8;
  background: #f1f5f9;
  padding: 2px 8px;
  border-radius: 10px;
}

/* 回收站 */
.recycle-bin {
  border-top: 1px solid #e2e8f0;
  padding-top: 20px;
  margin-top: 20px;
}

.recycle-bin-content {
  display: flex;
  align-items: center;
  padding: 12px;
  border-radius: 6px;
  color: #64748b;
  cursor: pointer;
  transition: all 0.2s ease;
}

.recycle-bin-content:hover {
  background: #fef2f2;
  color: #ef4444;
}

.recycle-bin-content .el-icon {
  margin-right: 10px;
  font-size: 18px;
}

.recycle-count {
  margin-left: auto;
}

/* 主内容区 */
.main-content {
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

.toolbar-actions {
  display: flex;
  gap: 8px;
}

/* 文件展示区域 */
.file-display-area {
  flex: 1;
}

/* 网格视图 */
.file-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
  padding: 4px;
}

.file-card {
  background: white;
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.file-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
}

.file-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.file-type-badge {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  background: #acdb6f;
}

.file-actions {
  opacity: 0;
  transition: opacity 0.2s ease;
}

.file-card:hover .file-actions {
  opacity: 1;
}

.directory-item:hover .file-actions {
  opacity: 1;
}

.more-btn {
  color: #94a3b8;
  cursor: pointer;
  padding: 4px;
  border-radius: 4px;
}

.more-btn:hover {
  background: #f1f5f9;
  color: #475569;
}

.file-preview {
  position: relative;
  height: 140px;
  border-radius: 8px;
  overflow: hidden;
  margin-bottom: 12px;
  background: #f8fafc;
}

.thumbnail {
  width: 100%;
  height: 100%;
  background-size: cover;
  background-position: center;
}

.thumbnail-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #acdb6f, #8bc34a);
}

.file-favorite {
  position: absolute;
  top: 8px;
  right: 8px;
  background: rgba(255, 255, 255, 0.9);
  border-radius: 50%;
  width: 18px;
  height: 18px;
  line-height: 18px;
  padding: 4px;
}

.file-info {
  text-align: center;
}

.file-name {
  font-weight: 500;
  color: #1e293b;
  margin-bottom: 4px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.file-meta {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
  font-size: 12px;
  color: #64748b;
}

.file-title {
  display: flex;
  justify-content: space-around;
}

.new-file-card {
  border: 2px dashed #cbd5e1;
  background: #f8fafc;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 240px;
}

.new-file-card:hover {
  border-color: #7a9ce3;
  background: #f1f7ff;
}

.new-file-content {
  text-align: center;
  color: #64748b;
}

.new-file-text {
  margin-top: 12px;
  font-weight: 500;
}

/* 列表视图 */
.file-table {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
}

.file-name-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.file-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 8px;
  color: #acdb6f;
  background: #f8fafc;
}

.file-name-content {
  flex: 1;
}

.file-name-content .name {
  font-weight: 500;
  color: #1e293b;
}

.file-name-content .desc {
  font-size: 12px;
  color: #64748b;
  margin-top: 2px;
}

.favorite-icon {
  margin-left: 8px;
}

/* 空状态 */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px 20px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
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

/* 会员推广卡片 */
.promotion-card {
  background: linear-gradient(135deg, #fef3c7, #fbbf24);
  border-radius: 12px;
  padding: 20px;
  margin-top: 20px;
}

.promotion-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.promotion-text h3 {
  color: #92400e;
  margin-bottom: 4px;
}

.promotion-text p {
  color: #b45309;
  font-size: 14px;
}

.upgrade-btn {
  background: #92400e;
  border: none;
  font-weight: 500;
}

.upgrade-btn:hover {
  background: #78350f;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .file-space-container {
    grid-template-columns: 1fr;
    gap: 16px;
  }
  
  .sidebar {
    position: static;
  }
  
  .file-grid {
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
  }
}

@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    align-items: flex-start;
    gap: 20px;
    padding: 40px 20px 20px;
  }
  
  .file-grid {
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 12px;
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
  .file-grid {
    grid-template-columns: 1fr 1fr;
  }
  
  .promotion-content {
    flex-direction: column;
    gap: 12px;
    text-align: center;
  }
}
</style>