<template>
  <div class="profile-page">
    <!-- 头部渐变区域 -->
    <header class="profile-header">
      <div class="header-content">
        <h1 class="page-title">个人信息中心</h1>
      </div>
    </header>

    <div class="profile-container">
      <!-- 左侧：个人信息表单 -->
      <div class="profile-main">
        <el-card class="info-card">
          <template #header>
            <div class="card-header">
              <div class="header-left">
                <el-button
                  plain
                  class="back-home-inline-btn"
                  native-type="button"
                  @click="goToHome"
                >
                  <template #icon>
                    <el-icon><House /></el-icon>
                  </template>
                  返回首页
                </el-button>
                <svg class="icon user-icon" aria-hidden="true">
                  <use xlink:href="#icon-user"></use>
                </svg>
                <span class="card-title">基本信息</span>
              </div>
              <el-tag 
                :type="getRankTagType(userInfo.user_rank)" 
                class="rank-tag"
              >
                {{ getUserRankText(userInfo.user_rank) }}
              </el-tag>
            </div>
          </template>

          <el-form 
            ref="userFormRef" 
            :model="userInfo" 
            :rules="formRules" 
            label-width="100px" 
            class="profile-form"
          >
            <!-- 账号信息 -->
            <div class="form-section">
              <h3 class="section-title">账户信息</h3>
              <el-form-item label="账号" prop="account">
                <span>{{ userInfo.account }}</span>
              </el-form-item>

              <el-form-item label="昵称" prop="name">
                <el-input 
                  v-model="userInfo.name" 
                  placeholder="请输入昵称"
                  maxlength="20"
                  show-word-limit
                />
              </el-form-item>

              <el-form-item label="个人描述" prop="info">
                <el-input
                  v-model="userInfo.info"
                  type="textarea"
                  :rows="3"
                  placeholder="简单介绍一下自己吧～"
                  maxlength="200"
                  show-word-limit
                />
              </el-form-item>
            </div>

            <!-- 联系信息 -->
            <div class="form-section">
              <h3 class="section-title">联系信息</h3>
              <el-form-item label="邮箱" prop="email">
                <el-input 
                  v-model="userInfo.email" 
                  placeholder="请输入邮箱地址"
                  :prefix-icon="Message"
                />
              </el-form-item>

              <el-form-item label="手机号" prop="phone">
                <el-input 
                  v-model="userInfo.phone" 
                  placeholder="请输入手机号码"
                  :prefix-icon="Phone"
                />
              </el-form-item>

              <el-form-item label="性别" prop="gender">
                <el-radio-group v-model="userInfo.gender">
                  <el-radio :value="1">男</el-radio>
                  <el-radio :value="0">女</el-radio>
                </el-radio-group>
              </el-form-item>
            </div>

            <!-- 表单操作按钮 -->
            <div class="form-actions">
              <el-button 
                type="primary" 
                :loading="saving" 
                @click="saveProfile"
                class="save-btn"
              >
                保存修改
              </el-button>
              <el-button @click="resetForm">重置</el-button>
            </div>
          </el-form>
        </el-card>
      </div>

      <!-- 右侧：头像和密码修改 -->
      <div class="profile-sidebar">
        <!-- 头像上传卡片 -->
        <el-card class="avatar-card">
          <template #header>
            <div class="card-header">
              <svg class="icon camera-icon" aria-hidden="true">
                <use xlink:href="#icon-camera"></use>
              </svg>
              <span class="card-title">头像设置</span>
            </div>
          </template>

          <div class="avatar-upload-area">
            <!-- 头像预览，点击放大 -->
            <div 
              class="avatar-preview"
              :class="{ 'has-avatar': userInfo.avatar }"
              @click="showAvatarPreview"
            >
              <img 
                v-if="userInfo.avatar" 
                :src="userInfo.avatar" 
                alt="用户头像"
                class="avatar-image"
              />
              <div v-else class="avatar-placeholder">
                <svg width="48" height="48" viewBox="0 0 24 24" fill="#909399">
                  <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 3c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3zm0 14.2c-2.5 0-4.71-1.28-6-3.22.03-1.99 4-3.08 6-3.08 1.99 0 5.97 1.09 6 3.08-1.29 1.94-3.5 3.22-6 3.22z"/>
                </svg>
              </div>
            </div>

            <!-- 头像操作按钮 -->
            <div class="avatar-actions">
              <input 
                type="file" 
                ref="avatarInputRef"
                accept="image/*"
                @change="handleAvatarChange"
                class="avatar-input"
              />
              <el-button 
                type="primary" 
                plain 
                @click="triggerAvatarUpload"
                class="upload-btn"
              >
                更换头像
              </el-button>
              <p class="upload-tip">支持 JPG、PNG 格式，大小不超过 5MB</p>
            </div>
          </div>
        </el-card>

        <!-- 积分卡片 -->
        <el-card class="points-card">
          <template #header>
            <div>
                <svg class="icon trophy-icon" aria-hidden="true">
                    <use xlink:href="#icon-trophy"></use>
                </svg>
                <span class="card-title">
                    我的积分
                    <span class="current-points">{{ userInfo.point }}</span>
                </span>
            </div>
          </template>
        </el-card>

        <!-- 密码修改卡片 -->
        <el-card class="password-card">
          <template #header>
            <div class="card-header">
              <svg class="icon lock-icon" aria-hidden="true">
                <use xlink:href="#icon-lock"></use>
              </svg>
              <span class="card-title">账户安全</span>
            </div>
          </template>

          <div class="password-content">
            <div class="security-status">
              <div class="status-item">
                <el-icon :size="18" color="#67C23A">
                  <CircleCheck />
                </el-icon>
                <span>邮箱已验证</span>
              </div>
              <div class="status-item" v-if="userInfo.phone">
                <el-icon :size="18" color="#67C23A">
                  <CircleCheck />
                </el-icon>
                <span>手机已验证</span>
              </div>
            </div>

            <div class="password-actions">
              <el-button 
                type="warning" 
                plain 
                @click="goToChangePassword"
                class="change-password-btn"
              >
                <template #icon>
                  <el-icon><Key /></el-icon>
                </template>
                修改密码
              </el-button>
              <p class="security-tip">建议定期更换密码，保障账户安全</p>
            </div>
          </div>
        </el-card>
      </div>
    </div>

    <!-- 头像放大预览模态框 -->
    <div 
      v-if="avatarPreviewVisible" 
      class="avatar-preview-modal"
      @click.self="closeAvatarPreview"
    >
      <div class="preview-content">
        <!-- 关闭按钮 -->
        <div class="preview-close" @click="closeAvatarPreview">
          <el-icon :size="24"><Close /></el-icon>
        </div>
        
        <!-- 预览图片 -->
        <div class="preview-image-container">
          <img 
            v-if="userInfo.avatar" 
            :src="userInfo.avatar" 
            alt="头像预览"
            class="preview-image"
          />
          <div v-else class="preview-placeholder">
            <el-icon :size="80" color="#909399">
              <User />
            </el-icon>
            <p class="placeholder-text">暂无头像</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, toRaw, unref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox, type FormInstance, type FormRules } from 'element-plus'
import { Message, Phone, CircleCheck, Key, Close, Download, Upload, User, House } from '@element-plus/icons-vue'
import { useUserStore } from '@/stores/userStore'
import { storeToRefs } from 'pinia'
import { Reg } from '@/check/constant'
import { FileRequest, UserRequest } from '@/axios/request'

const userStore = useUserStore();
const router = useRouter();
//绑定的表单对象
const userFormRef = ref<FormInstance>()
//头像上传输入框引用
const avatarInputRef = ref<HTMLInputElement>()

// 用户信息
const userInfo = userStore.userInfo;

// 头像预览模态框显示状态
const avatarPreviewVisible = ref(false)

// 表单验证规则
const formRules: FormRules = {
  name: [
    { required: true, message: '请输入昵称', trigger: 'blur' },
    { min: 2, max: 20, message: '昵称长度在 2 到 20 个字符', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱地址', trigger: 'blur' },
    { pattern: Reg.email, message: '请输入正确的邮箱地址', trigger: 'blur' }
  ],
  phone: [
    { required: true, message: '请输入手机号码', trigger: 'blur' },
    { pattern: Reg.phone, message: '请输入正确的手机号码', trigger: 'blur' }
  ]
}

// 用户等级配置
const levels = [
  { value: 0, label: '普通', color: '#909399' },
  { value: 1, label: 'VIP', color: '#409EFF' },
  { value: 2, label: 'SVIP', color: '#E6A23C' }
]

const saving = ref(false)

// 获取用户等级文本
const getUserRankText = (rank: number) => {
  const level = levels.find(l => l.value === rank)
  return level ? level.label : '普通'
}

// 获取等级标签类型
const getRankTagType = (rank: number) => {
  switch (rank) {
    case 2: return 'warning' // SVIP
    case 1: return 'success' // VIP
    default: return 'info'   // 普通
  }
}

// 点击头像预览（放大显示）
const showAvatarPreview = () => {
  avatarPreviewVisible.value = true
  // 阻止背景滚动
  document.body.style.overflow = 'hidden'
}

// 关闭头像预览
const closeAvatarPreview = () => {
  avatarPreviewVisible.value = false
  // 恢复背景滚动
  document.body.style.overflow = ''
}

// 触发头像上传
const triggerAvatarUpload = () => {
  avatarInputRef.value?.click()
}

// 处理头像选择
const handleAvatarChange = (event: Event) => {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]
  
  if (!file) return
  
  // 验证文件大小
  if (file.size > 5 * 1024 * 1024) {
    ElMessage.error('图片大小不能超过 5MB')
    return
  }
  
  // 验证文件类型
  if (!file.type.startsWith('image/')) {
    ElMessage.error('请选择图片文件')
    return
  }
  
  // 创建预览URL
  const reader = new FileReader()
  reader.onload = async (e) => {
    //const result = e.target?.result as string;  //获得Base64编码格式的URL
    FileRequest.delFile(userInfo.avatar);
    try{
        const res = await FileRequest.uploadFile(file);
        if(res.code === 1){
            userInfo.avatar = res.data;
            ElMessage.success('头像已更新');
        }else{
            ElMessage.error(res.msg);
        }
    }catch(err){
        console.error(err);
        ElMessage.error('头像上传失败');
        return
    }
    
  }
  reader.readAsDataURL(file)
  
  // 清空input，以便下次选择同一文件也能触发change事件
  input.value = ''
}

// 保存个人信息
const saveProfile = async () => {
    if (!userFormRef.value){
        return
    }
  
  try {
    // 验证表单
    await userFormRef.value.validate()
    saving.value = true  
    // 调用更新用户信息的API
    const res = await UserRequest.setUserInfo(userInfo)
    if(res.code === 1){
        // 更新 Pinia store
        userStore.loadUserFromStorage();
        ElMessage.success('个人信息已保存');
    }else{
      ElMessage.error(res.msg)
    }
  } catch (error) {
    console.error('保存失败:', error)
  } finally {
    saving.value = false
  }
}

// 重置表单
const resetForm = () => {
  ElMessageBox.confirm('确定要放弃所有修改吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    // 重置表单数据
    Object.assign(userInfo, userStore.defaultUserInfo);
    ElMessage.info('已重置所有修改')
  })
}

// 跳转到修改密码页面
const goToChangePassword = () => {
  router.push('/updatePassword')
}

function goToHome(): void {
  router.push({ name: 'home' });
}
</script>

<style scoped>
/* 页面整体样式 */
.profile-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
}

/* 头部渐变区域
 * 主内容区用负 margin 上移后会与页眉矩形重叠；页眉块在部分层叠规则下会“按住”重叠区的点击，
 * 导致下方卡片（尤其 el-card 头部按钮）收不到 pointer 事件。
 * 装饰性页眉不拦截事件，仅标题区域可交互；主容器提高 z-index 保证内容始终在上层。
 */
.profile-header {
  position: relative;
  z-index: 0;
  height: 180px;
  overflow: hidden;
  pointer-events: none;
}

.header-content {
    position: relative;
    z-index: 1;
    pointer-events: auto;
    padding: 40px 10px 0px;
    text-align: center;
    color: white;
    text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.page-title {   
    color: #1e293b;
    font-size: 2.5rem;
    font-weight: 700;
    display: block;
    margin-top: 0px;
}

/* 主容器 */
.profile-container {
  position: relative;
  z-index: 1;
  max-width: 1200px;
  margin: -60px auto 40px;
  padding: 0 20px;
  display: grid;
  grid-template-columns: 1fr 380px;
  gap: 24px;
}

.back-home-inline-btn {
  flex-shrink: 0;
  font-weight: 500;
  color: #475569;
  border-color: #e2e8f0;
  background: rgba(248, 250, 252, 0.95);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
}

.back-home-inline-btn:hover {
  color: #2563eb;
  border-color: #bfdbfe;
  background: #eff6ff;
}

/* 左侧主区域 */
.profile-main {
  grid-column: 1;
}

.info-card {
  border-radius: 12px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
  overflow: hidden;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 4px 0;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.icon {
  width: 20px;
  height: 20px;
  fill: currentColor;
}

.user-icon {
  color: #7a9ce3;
}

.card-title {
  font-size: 1.2rem;
  font-weight: 600;
  color: #1e293b;
}

.rank-tag {
  font-weight: 500;
  padding: 4px 12px;
}

/* 表单样式 */
.profile-form {
  padding: 8px 4px;
}

.form-section {
  margin-bottom: 32px;
}

.section-title {
  font-size: 1.1rem;
  font-weight: 600;
  color: #334155;
  margin-bottom: 20px;
  padding-bottom: 8px;
  border-bottom: 2px solid #f1f5f9;
}

:deep(.el-form-item__label) {
  color: #64748b;
  font-weight: 500;
}

.rank-0 { color: #909399; }
.rank-1 { color: #409EFF; }
.rank-2 { color: #E6A23C; }

/* 表单操作按钮 */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid #e2e8f0;
}

.save-btn {
  background: linear-gradient(135deg, #7a9ce3 0%, #5a8ce0 100%);
  border: none;
  padding: 10px 24px;
  font-weight: 500;
}

.save-btn:hover {
  background: linear-gradient(135deg, #6a8cd3 0%, #4a7cd0 100%);
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(90, 140, 224, 0.3);
}

/* 右侧侧边栏 */
.profile-sidebar {
  grid-column: 2;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.avatar-card,
.password-card,
.points-card {
  border-radius: 12px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
}

.camera-icon { color: #f59e0b; }
.lock-icon { color: #10b981; }
.trophy-icon { color: #8b5cf6; }

/* 头像上传区域 */
.avatar-upload-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
}

.avatar-preview {
  position: relative;
  width: 140px;
  height: 140px;
  border-radius: 50%;
  background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
  cursor: pointer;
  overflow: hidden;
  border: 3px solid white;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.avatar-preview:hover {
  transform: scale(1.02);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
}

.avatar-preview:hover .avatar-overlay {
  opacity: 1;
}

.avatar-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.avatar-preview:hover .avatar-image {
  transform: scale(1.05);
}

.avatar-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.avatar-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.avatar-overlay svg {
  width: 32px;
  height: 32px;
}

.avatar-input {
  display: none;
}

.avatar-actions {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.upload-btn {
  padding: 8px 20px;
}

.upload-tip {
  font-size: 12px;
  color: #94a3b8;
  text-align: center;
  margin: 0;
}

/* 密码修改区域 */
.password-content {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.security-status {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 12px;
  background: #f0fdf4;
  border-radius: 8px;
  border: 1px solid #bbf7d0;
}

.status-item {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #166534;
  font-size: 14px;
}

.change-password-btn {
  width: 100%;
  padding: 12px;
  font-weight: 500;
}

.security-tip {
  font-size: 12px;
  color: #94a3b8;
  text-align: center;
  margin: 0;
}

.current-points {
  font-size: 1.2rem;
  font-weight: 600;
  color: #f59e0b;
}

.level {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.level-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: #e2e8f0;
  transition: all 0.3s ease;
}

.level-dot.active {
  background: #7a9ce3;
  transform: scale(1.2);
  box-shadow: 0 0 0 3px rgba(122, 156, 227, 0.2);
}

.level-label {
  font-size: 11px;
  color: #64748b;
  font-weight: 500;
}

/* 头像放大预览模态框 */
.avatar-preview-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 9999;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(5px);
  animation: modal-fade-in 0.3s ease;
}

@keyframes modal-fade-in {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.preview-content {
  background: white;
  border-radius: 16px;
  padding: 20px;
  max-width: 90vw;
  max-height: 90vh;
  position: relative;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  animation: content-slide-up 0.3s ease;
}

@keyframes content-slide-up {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.preview-close {
  position: absolute;
  top: 16px;
  right: 16px;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: rgba(0, 0, 0, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
  z-index: 10;
}

.preview-close:hover {
  background: rgba(0, 0, 0, 0.2);
  transform: rotate(90deg);
}

.preview-close .el-icon {
  color: white;
}

.preview-image-container {
  width: 400px;
  height: 400px;
  border-radius: 12px;
  overflow: hidden;
  background: #f8fafc;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
}

.preview-image {
  width: 100%;
  height: 100%;
  object-fit: contain;
  transition: transform 0.3s ease;
}

.preview-image:hover {
  transform: scale(1.02);
}

.preview-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #909399;
}

.placeholder-text {
  margin-top: 16px;
  font-size: 16px;
}

/* 响应式设计 */
@media (max-width: 992px) {
  .profile-container {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .profile-sidebar {
    grid-column: 1;
  }
}

@media (max-width: 768px) {
  .profile-header {
    height: 160px;
  }
  
  .page-title {
    font-size: 2rem;
  }
  
  .profile-container {
    margin-top: -40px;
  }
  
  .form-actions {
    flex-direction: column;
  }
  
  .form-actions .el-button {
    width: 100%;
  }
  
  /* 响应式头像预览 */
  .preview-image-container {
    width: 300px;
    height: 300px;
  }
}

@media (max-width: 480px) {
  .profile-header {
    height: 140px;
  }
  
  .header-content {
    padding-top: 40px;
  }
  
  .card-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }
  
  /* 响应式头像预览 */
  .preview-image-container {
    width: 250px;
    height: 250px;
  }
}

@media (max-width: 320px) {
  .preview-image-container {
    width: 200px;
    height: 200px;
  }
}
</style>