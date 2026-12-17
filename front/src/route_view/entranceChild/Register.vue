<template>
    <!-- 注册卡片 -->
    <el-card class="register-card">
      <div class="register-header">
        <div class="logo-placeholder">
          <span class="logo-text">魔法羽毛</span>
        </div>
        <h2 class="register-title">用户注册</h2>
        <p class="register-subtitle">注册账号，解锁完整绘图功能</p>
      </div>

      <!-- 注册表单 -->
      <el-form
        ref="registerFormRef"
        :model="registerForm"
        :rules="registerRules"
        class="register-form"
        label-width="80px"
        @submit.prevent="handleRegister"
      >
        <!-- 昵称（必填） -->
        <el-form-item label="昵称" prop="name">
          <el-input
            v-model="registerForm.name"
            placeholder="请输入您的昵称"
            prefix-icon="User"
            size="large"
            class="form-input"
          />
        </el-form-item>

        <!-- 性别（必填，男/女） -->
        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="registerForm.gender" size="large" class="gender-group">
            <el-radio label="1" class="gender-radio">男</el-radio>
            <el-radio label="0" class="gender-radio">女</el-radio>
          </el-radio-group>
        </el-form-item>

        <!-- 手机号（必填，符合手机号规则） -->
        <el-form-item label="手机号" prop="phone">
          <el-input
            v-model="registerForm.phone"
            placeholder="请输入您的手机号"
            prefix-icon="Phone"
            size="large"
            class="form-input"
          />
        </el-form-item>

        <!-- 邮箱（必填，符合邮箱规则） -->
        <el-form-item label="邮箱" prop="email">
          <el-input
            v-model="registerForm.email"
            placeholder="请输入您的邮箱"
            prefix-icon="Message"
            size="large"
            class="form-input"
          />
        </el-form-item>

        <!-- 邮箱验证码（必填） -->
        <el-form-item label="验证码" prop="code">
          <div class="code-input-wrapper">
            <el-input
              v-model="registerForm.code"
              placeholder="请输入邮箱验证码"
              prefix-icon="Lock"
              size="large"
              class="form-input code-input"
              maxlength="6"
            />
            <el-button
              type="primary"
              size="large"
              class="send-code-btn"
              :disabled="countdown > 0 || !registerForm.email"
              @click="handleSendCode"
            >
              {{ countdown > 0 ? `${countdown}秒后重试` : '获取验证码' }}
            </el-button>
          </div>
        </el-form-item>

        <!-- 密码（必填，6-20位）-->
        <el-form-item label="密码" prop="password">
          <el-input
            v-model="registerForm.password"
            type="password"
            placeholder="请输入密码（6-20位）"
            prefix-icon="Lock"
            size="large"
            class="form-input"
            show-password
          />
        </el-form-item>

        <!-- 确认密码（必填，与密码一致） -->
        <el-form-item label="确认密码" prop="confirmPassword">
          <el-input
            v-model="registerForm.confirmPassword"
            type="password"
            placeholder="请再次输入密码"
            prefix-icon="Lock"
            size="large"
            class="form-input"
            show-password
          />
        </el-form-item>

        <!-- 注册按钮 -->
        <el-form-item class="submit-item">
          <el-button
            type="primary"
            size="large"
            class="register-btn"
            @click="handleRegister"
            :loading="registerLoading"
          >
            注册
          </el-button>
        </el-form-item>

        <!-- 跳转登录提示 -->
        <div class="login-tip">
          已有账号？<el-link type="primary" @click="goToLogin">立即登录</el-link>
        </div>
      </el-form>
    </el-card>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import type { IResult } from '../../axios/types';
import { UserRequest, MailRequest } from '../../axios/request';

const router = useRouter();

// 表单相关
const registerFormRef = ref();
const registerLoading = ref(false);
const countdown = ref(0);

const registerForm = reactive({
  name: '',
  gender: '1',
  phone: '',
  email: '',
  code: '',
  password: '',
  confirmPassword: ''
});

// 自定义验证规则：确认密码
const validateConfirmPassword = (rule: any, value: any, callback: any) => {
  if (value === '') {
    callback(new Error('请再次输入密码'));
  } else if (value !== registerForm.password) {
    callback(new Error('两次输入的密码不一致'));
  } else {
    callback();
  }
};

// 表单校验规则
const registerRules = reactive({
  name: [
    { required: true, message: '请输入昵称', trigger: 'blur' },
    { min: 2, max: 20, message: '昵称长度在2-20个字符', trigger: 'blur' }
  ],
  gender: [
    { required: true, message: '请选择性别', trigger: 'change' }
  ],
  phone: [
    { required: true, message: '请输入手机号', trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ],
  code: [
    { required: true, message: '请输入验证码', trigger: 'blur' },
    { len: 6, message: '验证码为6位数字', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度在6-20个字符', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, validator: validateConfirmPassword, trigger: 'blur' }
  ]
});

// 发送验证码
async function handleSendCode() {
  // 先验证邮箱格式
  try {
    await registerFormRef.value.validateField('email');
  } catch (err) {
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
    const res: IResult = await MailRequest.sendCode(registerForm.email);
    console.log('发送验证码响应:', res);

    if (res.code === 1) {
      ElMessage.success('验证码已发送，请查收邮件');
    } else {
      ElMessage.error(res.msg || '发送失败，请稍后重试');
      // 如果发送失败，重置倒计时
      clearInterval(timer);
      countdown.value = 0;
    }
  } catch (err) {
    console.error('发送验证码错误:', err);
    ElMessage.error('发送失败，请稍后重试');
    // 如果发送失败，重置倒计时
    clearInterval(timer);
    countdown.value = 0;
  }
}

// 注册
async function handleRegister() {
  try {
    await registerFormRef.value.validate();
    registerLoading.value = true;

    // 转换gender为number类型
    const submitData = {
      ...registerForm,
      gender: parseInt(registerForm.gender)
    };

    const res: IResult = await UserRequest.register(submitData);
    if (res.code === 1) {
      ElMessage.success('注册成功！请登录');
      router.push({ name: 'login' });
    } else {
      ElMessage.error(res.msg || '注册失败，请稍后重试');
    }
  } catch (err) {
    console.error(err);
  } finally {
    registerLoading.value = false;
  }
}

// 跳转到登录页
const goToLogin = () => {
  router.push({ name: 'login' });
};
</script>

<style scoped>
/* 注册卡片 */
.register-card {
  width: 100%;
  max-width: 500px;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
  border: none;
  overflow: hidden;
}

/* 注册头部 */
.register-header {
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

.register-title {
  font-size: 24px;
  color: #333;
  margin-bottom: 8px;
  font-weight: 600;
}

.register-subtitle {
  font-size: 14px;
  color: #666;
}

/* 注册表单 */
.register-form {
  padding: 0 32px 32px;
}

.form-input {
  --el-input-border-radius: 8px;
}

/* 验证码输入框容器 */
.code-input-wrapper {
  display: flex;
  gap: 8px;
  width: 100%;
}

.code-input {
  flex: 1;
}

.send-code-btn {
  flex-shrink: 0;
  width: 120px;
  border-radius: 8px;
}

/* 性别选择 */
.gender-group {
  width: 100%;
  display: flex;
  gap: 16px;
  align-items: center;
}

.gender-radio {
  --el-radio-button-border-radius: 6px;
  --el-radio-button-active-bg: linear-gradient(135deg, #4f46e5 0%, #2563eb 100%);
}

/* 注册按钮 */
.submit-item {
  margin-top: 16px;
}

.register-btn {
  width: 100%;
  padding: 12px 0;
  border-radius: 8px;
  background: linear-gradient(135deg, #4f46e5 0%, #2563eb 100%);
  border: none;
}

/* 跳转登录提示 */
.login-tip {
  text-align: center;
  margin-top: 16px;
  font-size: 14px;
  color: #666;
}

/* 响应式适配 */
@media (max-width: 480px) {
  .register-card {
    max-width: 100%;
  }

  .register-form {
    padding: 0 24px 24px;
  }

  .send-code-btn {
    width: 100px;
    font-size: 13px;
  }
}
</style>
