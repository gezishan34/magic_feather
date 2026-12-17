<template>
    <header class="app-header">
        <!-- 左侧Logo占位 -->
        <div class="logo-wrapper">
            <div class="logo-placeholder">
                <span class="logo-text">魔法羽毛</span>
            </div>
        </div>

        <!-- 右侧：根据登录状态动态渲染（登录/注册按钮 OR 用户头像） -->
        <div class="auth-area">
            <!-- 未登录：显示登录/注册按钮 -->
            <div class="auth-buttons" v-if="!isLoggedIn">
                <button class="btn login-btn" @click="goLoginOrRegister">登录/注册</button>
            </div>

            <!-- 已登录：显示用户头像 + 下拉菜单 -->
            <div class="user-info" v-else>
                <div class="user-dropdown" ref="dropdownRef">
                    <!-- 头像区域 -->
                    <div class="dropdown-trigger" @click="toggleDropdown">
                        <div class="avatar-container">
                            <img 
                                :src="userInfo.avatar" 
                                class="user-avatar" 
                                alt="用户头像"
                            />
                            <span class="dropdown-arrow" :class="{ 'rotated': isDropdownOpen }">
                                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                    <polyline points="6 9 12 15 18 9"></polyline>
                                </svg>
                            </span>
                        </div>
                        <span class="user-name" v-if="userInfo.name">{{ userInfo.name }}</span>
                    </div>

                    <!-- 下拉菜单 -->
                    <transition name="dropdown-fade">
                        <div class="dropdown-menu" v-show="isDropdownOpen">
                            <div class="menu-header">
                                <img 
                                    :src="userInfo.avatar" 
                                    class="menu-avatar" 
                                    alt="用户头像"
                                    @click="handleMenuItemClick('personal')"
                                />
                                <div class="menu-user-info">
                                    <div class="menu-username">{{ userInfo.name || '用户' }}</div>
                                    <div class="menu-account">{{ userInfo.account || '游客' }}</div>
                                </div>
                            </div>
                            <div class="menu-divider"></div>
                            <div class="menu-items">
                                <div class="menu-item" @click="handleMenuItemClick('profile')">
                                    <span class="menu-icon">
                                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                            <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                                            <circle cx="12" cy="7" r="4"></circle>
                                        </svg>
                                    </span>
                                    <span>个人文档中心</span>
                                </div>
                                <div class="menu-item" @click="handleMenuItemClick('settings')">
                                    <span class="menu-icon">
                                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                            <circle cx="12" cy="12" r="3"></circle>
                                            <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
                                        </svg>
                                    </span>
                                    <span>设置</span>
                                </div>
                                <div class="menu-divider"></div>
                                <div class="menu-item logout-item" @click="handleMenuItemClick('logout')">
                                    <span class="menu-icon">
                                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
                                            <polyline points="16 17 21 12 16 7"></polyline>
                                            <line x1="21" y1="12" x2="9" y2="12"></line>
                                        </svg>
                                    </span>
                                    <span>退出登录</span>
                                </div>
                            </div>
                        </div>
                    </transition>
                </div>
            </div>
        </div>
    </header>

    <div class="home-container">
        <!-- 头部英雄区 -->
        <section class="hero-section">
            <div class="hero-content">
                <h1 class="hero-title">轻量级在线绘图工具</h1>
                <p class="hero-desc">
                    简单、高效、免安装的在线绘图工具，支持多种图形绘制、样式自定义、快捷键操作，满足您的快速绘图需求
                </p>
                <el-button 
                    type="primary" 
                    size="large" 
                    class="start-btn"
                    @click="navigateToEditor"
                >
                    立即开始绘图
                </el-button>
            </div>
        </section>

        <!-- 核心特性区 -->
        <section class="features-section">
            <div class="section-title">核心特性</div>
            <div class="features-grid">
                <el-card class="feature-card">
                    <div class="feature-icon">
                        <svg class="icon" aria-hidden="true">
                            <use :xlink:href="spriteIconHref(IconId.Tool)"></use>
                        </svg>
                    </div>
                    <div class="feature-title">便捷工具栏</div>
                    <div class="feature-desc">
                        左侧呼出图形菜单，底部绘制样式，快速执行常用功能，便捷切换工具栏
                    </div>
                </el-card>

                <el-card class="feature-card">
                    <div class="feature-icon">
                        <svg class="icon" aria-hidden="true">
                            <use :xlink:href="spriteIconHref(IconId.Pigment)"></use>
                        </svg>
                    </div>
                    <div class="feature-title">灵活的样式定制</div>
                    <div class="feature-desc">
                        自定义描边/填充颜色、线条粗细、透明度、线条类型，精细调整图形样式
                    </div>
                </el-card>

                <el-card class="feature-card">
                    <div class="feature-icon">
                        <svg class="icon" aria-hidden="true">
                            <use :xlink:href="spriteIconHref(IconId.Lightning)"></use>
                        </svg>
                    </div>
                    <div class="feature-title">高效快捷键操作</div>
                    <div class="feature-desc">
                        支持撤销/还原、复制/粘贴、画布缩放/移动等快捷键，提升绘图效率
                    </div>
                </el-card>
            </div>
        </section>
    </div>

    <!-- 页脚 -->
    <footer class="footer">
        <div class="footer-content">
            <div class="copyright">© 2025 轻量级在线绘图工具 - 保留所有权利</div>
            <div class="icp-info">
                <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">
                    赣ICP备2026003081号-1
                </a>
            </div>
            <div class="links">
                <el-link type="info" href="#help">使用帮助</el-link>
                <el-link type="info" href="#feedback">意见反馈</el-link>
                <el-link type="info" href="#privacy">隐私政策</el-link>
            </div>
        </div>
    </footer>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router';
import { ref, onMounted, onBeforeUnmount } from 'vue';
import { IconId, spriteIconHref } from '@/icons/registry';
import { ElMessage } from 'element-plus';
import { useUserStore } from '@/stores/userStore';
import { storeToRefs } from 'pinia';

const router = useRouter();
const userStore = useUserStore();
userStore.loadUserFromStorage();  //加载用户数据
// 登录状态
const {isLoggedIn, userInfo} = storeToRefs(userStore);

// 下拉菜单状态
const isDropdownOpen = ref(false);
const dropdownRef = ref<HTMLElement>();


// 页面挂载时
onMounted(() => {
    // 点击页面其他地方关闭下拉菜单
    document.addEventListener('click', handleClickOutside);
});

onBeforeUnmount(() => {
    document.removeEventListener('click', handleClickOutside);
});

// 点击外部关闭下拉菜单
const handleClickOutside = (event: MouseEvent) => {
    if (dropdownRef.value && !dropdownRef.value.contains(event.target as Node)) {
        isDropdownOpen.value = false;
    }
};

// 切换下拉菜单
const toggleDropdown = () => {
    isDropdownOpen.value = !isDropdownOpen.value;
};

// 处理菜单项点击
const handleMenuItemClick = (command: string) => {
    isDropdownOpen.value = false;
    
    switch (command) {
        case 'personal':
            router.push('/personal');
            break;
        case 'profile':
            router.push('/profile');
            break;
        case 'settings':
            ElMessage.info('进入设置');
            // router.push('/settings');
            break;
        case 'logout':
            logoutHandle();
            break;
    }
};

// 导航到登录/注册页
const goLoginOrRegister = () => {
    router.push({name:'login'});
};

// 导航到绘图编辑器
const navigateToEditor = () => {
    router.push('/editor');
};

// 退出登录逻辑
const logoutHandle = () => {
    userStore.clearData();
    // 提示退出成功
    ElMessage.success('已成功退出登录');
    router.replace('/');
}
</script>

<style scoped>
/* 渐变头部核心样式 */
.app-header {
    height: 64px;
    padding: 0 24px;
    background: linear-gradient(135deg, #acdb6f 0%, #7a9ce3 50%, #da9550 100%);
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 2000;
}

/* Logo样式保持不变 */
.logo-wrapper {
  display: flex;
  align-items: center;
}

.logo-placeholder {
  width: 140px;
  height: 40px;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.2) 0%, rgba(255, 255, 255, 0.1) 100%);
  backdrop-filter: blur(8px);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-weight: 600;
  font-size: 16px;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

/* 用户信息区域 */
.user-info {
    position: relative;
}

.user-dropdown {
    position: relative;
    display: flex;
    align-items: center;
}

/* 触发区域 */
.dropdown-trigger {
    display: flex;
    align-items: center;
    gap: 8px;
    cursor: pointer;
    padding: 4px 8px;
    border-radius: 8px;
    transition: background-color 0.2s ease;
}

.dropdown-trigger:hover {
    background: rgba(255, 255, 255, 0.1);
}

/* 头像容器 */
.avatar-container {
    position: relative;
    display: flex;
    align-items: center;
}

.user-avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid rgba(255, 255, 255, 0.8);
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    transition: all 0.3s ease;
}

.dropdown-trigger:hover .user-avatar {
    transform: scale(1.05);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}

/* 下拉箭头 */
.dropdown-arrow {
    margin-left: 4px;
    color: rgba(255, 255, 255, 0.9);
    transition: transform 0.3s ease;
    display: flex;
    align-items: center;
}

.dropdown-arrow.rotated {
    transform: rotate(180deg);
}

/* 用户名 */
.user-name {
    color: white;
    font-weight: 500;
    font-size: 14px;
    text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
    max-width: 100px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* 下拉菜单动画 */
.dropdown-fade-enter-active,
.dropdown-fade-leave-active {
    transition: all 0.25s ease;
}

.dropdown-fade-enter-from,
.dropdown-fade-leave-to {
    opacity: 0;
    transform: translateY(-10px);
}

/* 下拉菜单 */
.dropdown-menu {
    position: absolute;
    top: calc(100% + 8px);
    right: 0;
    width: 240px;
    background: white;
    border-radius: 12px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.15), 0 0 1px rgba(0, 0, 0, 0.1);
    overflow: hidden;
    z-index: 3000;
    animation: dropdown-appear 0.2s ease;
}

@keyframes dropdown-appear {
    from {
        opacity: 0;
        transform: translateY(-8px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* 菜单头部 */
.menu-header {
    display: flex;
    align-items: center;
    padding: 16px;
    background: linear-gradient(135deg, #f5f7fa 0%, #e4e7ec 100%);
    border-bottom: 1px solid #eef0f3;
}

.menu-avatar {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid white;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    margin-right: 12px;
}

.menu-user-info {
    flex: 1;
    min-width: 0;
}

.menu-username {
    font-weight: 600;
    font-size: 15px;
    color: #2d3748;
    margin-bottom: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.menu-account {
    font-size: 12px;
    color: #718096;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* 分割线 */
.menu-divider {
    height: 1px;
    background: #eef0f3;
    margin: 4px 0;
}

/* 菜单项 */
.menu-items {
    padding: 8px 0;
}

.menu-item {
    display: flex;
    align-items: center;
    padding: 12px 16px;
    cursor: pointer;
    transition: all 0.2s ease;
    color: #4a5568;
    font-size: 14px;
}

.menu-item:hover {
    background: #f7fafc;
    color: #2d3748;
    padding-left: 20px;
}

.menu-item:hover .menu-icon {
    color: #4299e1;
}

.menu-icon {
    margin-right: 12px;
    color: #a0aec0;
    transition: color 0.2s ease;
    display: flex;
    align-items: center;
    width: 16px;
    height: 16px;
}

/* 退出登录项 */
.logout-item {
    color: #e53e3e;
}

.logout-item:hover {
    color: #c53030;
    background: #fff5f5;
}

.logout-item:hover .menu-icon {
    color: #e53e3e;
}

/* 响应式适配 */
@media (max-width: 768px) {
    .user-name {
        display: none;
    }
    
    .dropdown-menu {
        width: 200px;
        right: -8px;
    }
    
    .menu-header {
        padding: 12px;
    }
    
    .menu-avatar {
        width: 40px;
        height: 40px;
    }
}

/* 适配画布顶部间距（避免被头部遮挡） */
:deep(#canvas) {
  top: 64px !important;
  height: calc(100vh - 64px) !important;
}

/* 适配侧边栏位置（避免被头部遮挡） */
:deep(.sidebar-container) {
  top: calc(15vh + 64px) !important;
  height: calc(70vh - 64px) !important;
}
/* 渐变头部核心样式 */
.app-header {
    height: 64px;
    padding: 0 24px;
    /* 蓝紫渐变（从浅到深，适配编辑器风格） */
    background: linear-gradient(135deg, #acdb6f 0%, #7a9ce3 50%, #da9550 100%);
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    position: fixed; /* 头部固定在顶部 */
    top: 0;
    left: 0;
    right: 0;
    z-index: 2000; /* 确保头部在侧边栏/底部栏之上 */
}

/* Logo占位（渐变反色+磨砂效果） */
.logo-wrapper {
  display: flex;
  align-items: center;
}

.logo-placeholder {
  width: 140px;
  height: 40px;
  /* 浅白渐变+磨砂玻璃效果 */
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.2) 0%, rgba(255, 255, 255, 0.1) 100%);
  backdrop-filter: blur(8px);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-weight: 600;
  font-size: 16px;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.logo-text {
  white-space: nowrap;
}

/* 登录/注册 & 用户信息 容器统一样式 */
.auth-area {
  display: flex;
  align-items: center;
  gap: 12px;
}

/* 登录/注册按钮容器 */
.auth-buttons {
  display: flex;
  gap: 12px;
}

/* 通用按钮样式（适配渐变头部） */
.btn {
  padding: 8px 20px;
  border-radius: 6px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid transparent;
  backdrop-filter: blur(4px);
}

/* 登录按钮（透明磨砂+白色边框） */
.login-btn {
  background: rgba(255, 255, 255, 0.1);
  color: #fff;
  border-color: rgba(255, 255, 255, 0.3);
}

.login-btn:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.5);
  transform: translateY(-1px);
}

/* 注册按钮（纯白+渐变文字） */
.register-btn {
  background: #fff;
  /* 渐变文字适配头部 */
  background: linear-gradient(135deg, #908ce5 0%, #8099ce 100%);
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
  color: transparent;
  position: relative;
}

.register-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

/* 已登录：用户头像样式 */
.user-info {
  display: flex;
  align-items: center;
}

.avatar-wrapper {
  cursor: pointer;
  position: relative;
}

.user-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid rgba(255, 255, 255, 0.3);
  backdrop-filter: blur(4px);
  transition: all 0.3s ease;
}

.avatar-wrapper:hover .user-avatar {
  border-color: rgba(255, 255, 255, 0.8);
  transform: translateY(-1px);
}

/* 适配画布顶部间距（避免被头部遮挡） */
:deep(#canvas) {
  top: 64px !important; /* 画布向下偏移头部高度 */
  height: calc(100vh - 64px) !important; /* 画布高度减去头部高度 */
}

/* 适配侧边栏位置（避免被头部遮挡） */
:deep(.sidebar-container) {
  top: calc(15vh + 64px) !important; /* 侧边栏向下偏移头部高度 */
  height: calc(70vh - 64px) !important; /* 侧边栏高度适配 */
}

/* 全局容器 */
.home-container {
  width: 100%;
  min-height: 100vh;
  background-color: #ffffff;
  font-family: system-ui, Avenir, Helvetica, Arial, sans-serif;
}

/* 英雄区 */
.hero-section {
    margin-top: 60px;
    background-color: #f7f7f8;
    padding: 80px 20px;
    text-align: center;
    border-bottom: 1px solid #e6e6e6;
}

.hero-content {
  margin: 0 auto;
}

.hero-title {
  font-size: 2.5rem;
  color: #333;
  margin-bottom: 16px;
  font-weight: 600;
}

.hero-desc {
  font-size: 1.1rem;
  color: #666;
  line-height: 1.6;
  margin-bottom: 32px;
}

.start-btn {
  background-color: #2563eb;
  border-color: #2563eb;
  border-radius: 8px;
  padding: 12px 32px;
  font-size: 16px;
}

.start-btn:hover {
  background-color: #1d4ed8;
  border-color: #1d4ed8;
}

/* 通用区块标题 */
.section-title {
  font-size: 1.8rem;
  color: #333;
  text-align: center;
  margin: 60px 0 40px;
  font-weight: 600;
}

/* 特性区 */
.features-section {
  padding: 0 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.features-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 24px;
}

.feature-card {
    border: 1px solid #e6e6e6;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    background-color: #fff;
    padding: 32px 24px;
    text-align: center;
    transition: all 0.2s ease;
}

.feature-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    border-color: #dbeafe;
}

.feature-icon {
    /* background: #6fd6db; */
    width: 64px;
    height: 64px;
    margin: 0 auto 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #2563eb;
}

.feature-icon .icon {
  width: 100%;
  height: 100%;
  fill: currentColor;
}

.feature-title {
  font-size: 1.2rem;
  color: #333;
  margin-bottom: 12px;
  font-weight: 600;
}

.feature-desc {
  color: #666;
  line-height: 1.5;
  font-size: 0.95rem;
}

/* 页脚 */
.footer {
    box-sizing: border-box;
    width: 100%;
    background-color: #f7f7f8;
    padding: 32px 20px;
    color: #666;
}

.footer-content {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 16px;
}

/* 备案信息样式 */
.icp-info {
    font-size: 0.9rem;
}

.icp-info a {
    color: #666;
    text-decoration: none;
    transition: color 0.3s ease;
}

.icp-info a:hover {
    color: #2563eb;
    text-decoration: underline;
}

.links {
  display: flex;
  gap: 24px;
}

.links .el-link {
  color: #666 !important;
}

.links .el-link:hover {
  color: #2563eb !important;
}

.copyright {
  font-size: 0.9rem;
}

/* 响应式适配 */
@media (max-width: 768px) {
  .hero-title {
    font-size: 2rem;
  }

  .section-title {
    font-size: 1.5rem;
  }

  .user-avatar {
    width: 36px;
    height: 36px;
  }
}

/* 下拉菜单样式适配（穿透修改 Element Plus 组件） */
:deep(.el-dropdown-menu) {
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  border: 1px solid #e6e6e6;
}

:deep(.el-dropdown-item) {
  font-size: 14px;
  padding: 8px 16px;
}

:deep(.el-dropdown-item:hover) {
  background-color: #f7f7f8;
  color: #2563eb;
}
</style>