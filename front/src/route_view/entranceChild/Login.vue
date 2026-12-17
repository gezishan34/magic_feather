<template>
    <!-- 登录卡片 -->
    <el-card class="login-card">
      <div class="login-header">
        <div class="logo-placeholder">
          <span class="logo-text">魔法羽毛</span>
        </div>
        <h2 class="login-title">欢迎登录</h2>
        <p class="login-subtitle">登录后体验完整的绘图功能</p>
      </div>

      <!-- Tab切换 -->
      <el-tabs v-model="activeTab" class="login-tabs">
        <!-- 密码登录 -->
        <el-tab-pane label="密码登录" name="password">
          <el-form
            ref="passwordFormRef"
            :model="passwordForm"
            :rules="passwordRules"
            class="login-form"
            @submit.prevent="handlePasswordLogin"
          >
            <el-form-item prop="login_num">
              <el-input
                v-model="passwordForm.login_num"
                placeholder="请输入账号/邮箱"
                prefix-icon="User"
                size="large"
                class="form-input"
              />
            </el-form-item>

            <el-form-item prop="password">
              <el-input
                v-model="passwordForm.password"
                type="password"
                placeholder="请输入密码"
                prefix-icon="Lock"
                size="large"
                class="form-input"
                show-password
              />
            </el-form-item>

            <div class="remember-wrapper">
              <el-form-item prop="remember" class="remember-item">
                <el-checkbox v-model="passwordForm.remember">记住我</el-checkbox>
              </el-form-item>
              <el-link type="primary" class="forgot-link">忘记密码？</el-link>
            </div>

            <el-form-item class="submit-item">
              <el-button
                type="primary"
                size="large"
                class="login-btn"
                @click="handlePasswordLogin"
                :loading="loginLoading"
              >
                登录
              </el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <!-- 验证码登录 -->
        <el-tab-pane label="验证码登录" name="code">
          <el-form
            ref="codeFormRef"
            :model="codeForm"
            :rules="codeRules"
            class="login-form"
            @submit.prevent="handleCodeLogin"
          >
            <el-form-item prop="email">
              <el-input
                v-model="codeForm.email"
                placeholder="请输入邮箱"
                prefix-icon="Message"
                size="large"
                class="form-input"
              />
            </el-form-item>

            <el-form-item prop="code">
              <div class="code-input-wrapper">
                <el-input
                  v-model="codeForm.code"
                  placeholder="请输入验证码"
                  prefix-icon="Lock"
                  size="large"
                  class="form-input code-input"
                  maxlength="6"
                />
                <el-button
                  type="primary"
                  size="large"
                  class="send-code-btn"
                  :disabled="countdown > 0"
                  @click="handleSendCode"
                >
                  {{ countdown > 0 ? `${countdown}秒后重试` : '获取验证码' }}
                </el-button>
              </div>
            </el-form-item>

            <el-form-item class="submit-item">
              <el-button
                type="primary"
                size="large"
                class="login-btn"
                @click="handleCodeLogin"
                :loading="loginLoading"
              >
                登录
              </el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>
      </el-tabs>

      <div class="register-tip">
        还没有账号？<el-link type="primary" @click="goToRegister">立即注册</el-link>
      </div>
    </el-card>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import type { IResult } from '../../axios/types';
import { UserRequest, MailRequest } from '../../axios/request';
import { useUserStore } from '@/stores/userStore';

const router = useRouter();

// Tab切换
const activeTab = ref('password');

// 表单相关
const passwordFormRef = ref();
const codeFormRef = ref();
const loginLoading = ref(false);
const countdown = ref(0);

// 账号密码登录表单
const passwordForm = reactive({
  login_num: '',
  password: '',
  remember: false
});

// 验证码登录表单
const codeForm = reactive({
  email: '',
  code: ''
});

// 账号密码登录校验规则
const passwordRules = reactive({
  login_num: [
    { required: true, message: '请输入账号/邮箱', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
  ]
});

// 验证码登录校验规则
const codeRules = reactive({
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ],
  code: [
    { required: true, message: '请输入验证码', trigger: 'blur' },
    { len: 6, message: '验证码为6位数字', trigger: 'blur' }
  ]
});

// 账号密码登录
async function handlePasswordLogin() {
  try {
    await passwordFormRef.value.validate();
    loginLoading.value = true;
    const res: IResult = await UserRequest.login(passwordForm);
    if (res.code === 1) {
      ElMessage.success('登录成功！');
      await useUserStore().updateLoacalDate(res.data);
      router.push('/');
    } else {
      ElMessage.error(res.msg);
    }
  } catch (err) {
    console.error(err);
  } finally {
    loginLoading.value = false;
  }
}

// 验证码登录
async function handleCodeLogin() {
  try {
    await codeFormRef.value.validate();
    loginLoading.value = true;
    const res: IResult = await UserRequest.loginByEmailCode(codeForm.email, codeForm.code);
    if (res.code === 1) {
      ElMessage.success('登录成功！');
      await useUserStore().updateLoacalDate(res.data);
      router.push('/');
    } else {
      ElMessage.error(res.msg);
    }
  } catch (err) {
    console.error(err);
  } finally {
    loginLoading.value = false;
  }
}

// 发送验证码
async function handleSendCode() {
  // 验证邮箱格式
  if (!codeForm.email) {
    ElMessage.warning('请输入邮箱');
    return;
  }
  if (!/^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+(\.[a-zA-Z0-9_-]+)+$/.test(codeForm.email)) {
    ElMessage.warning('请输入正确的邮箱格式');
    return;
  }

  // 立即开始倒计时，防止重复点击
  countdown.value = 60;
  const timer = setInterval(() => {
    countdown.value--;
    if (countdown.value <= 0) {
      clearInterval(timer);
    }
  }, 1000);

  try {
    const res: IResult = await MailRequest.sendCode(codeForm.email);
    console.log('发送验证码响应:', res);

    if (res.code === 1) {
      ElMessage.success('验证码已发送，请查收邮件');
    } else {
      ElMessage.error(res.msg);
      // 如果发送失败，重置倒计时
      clearInterval(timer);
      countdown.value = 0;
    }
  } catch (err) {
    console.error('发送验证码错误:', err);
    ElMessage.error('发送验证码失败');
    // 如果发送失败，重置倒计时
    clearInterval(timer);
    countdown.value = 0;
  }
}

// 跳转到注册页
const goToRegister = () => {
  router.push({ name: 'register' });
};
</script>

<style scoped>
/* 登录卡片 */
.login-card {
  width: 100%;
  max-width: 420px;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
  border: none;
  overflow: hidden;
}

/* 登录头部 */
.login-header {
  text-align: center;
  padding: 24px 0;
  border-bottom: 1px solid #e5e7eb;
  margin-bottom: 24px;
}

.logo-placeholder {
  width: 120px;
  height: 40px;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.2) 0%, rgba(255, 255, 255, 0.1) 100%);
  backdrop-filter: blur(8px);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #2563eb;
  font-weight: 600;
  font-size: 16px;
  margin: 0 auto 16px;
  border: 1px solid rgba(37, 99, 235, 0.2);
}

.login-title {
  font-size: 24px;
  color: #333;
  margin-bottom: 8px;
  font-weight: 600;
}

.login-subtitle {
  font-size: 14px;
  color: #666;
}

/* Tab样式 */
.login-tabs {
  padding: 0 32px;
}

:deep(.el-tabs__nav-wrap) {
  display: flex;
  justify-content: center;
}

:deep(.el-tabs__nav-wrap::after) {
  display: none;
}

:deep(.el-tabs__item) {
  font-size: 15px;
  font-weight: 500;
}

:deep(.el-tabs__item.is-active) {
  color: #2563eb;
}

:deep(.el-tabs__active-bar) {
  background-color: #2563eb;
}

/* 登录表单 */
.login-form {
  padding: 24px 0 0;
}

.form-input {
  margin-bottom: 16px;
  --el-input-border-radius: 8px;
}

/* 验证码输入框容器 */
.code-input-wrapper {
  display: flex;
  gap: 12px;
  align-items: flex-start;
}

.code-input {
  flex: 1;
  margin-bottom: 0;
}

.send-code-btn {
  flex-shrink: 0;
  width: 120px;
  border-radius: 8px;
}

/* 记住我和忘记密码 */
.remember-wrapper {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding: 0 4px;
}

.remember-item {
  margin: 0 !important;
  flex: none !important;
}

.forgot-link {
  font-size: 14px;
  flex: none !important;
}

.login-btn {
  width: 100%;
  padding: 12px 0;
  border-radius: 8px;
  background: linear-gradient(135deg, #4f46e5 0%, #2563eb 100%);
  border: none;
}

.register-tip {
  text-align: center;
  margin-top: 16px;
  padding: 0 32px 32px;
  font-size: 14px;
  color: #666;
}
</style>
