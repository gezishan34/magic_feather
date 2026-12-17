<template>
    <div class="password-main">
    <el-card class="password-card">
        <template #header>
        <div class="card-header">
            <el-icon :size="20" color="#7a9ce3"><Key /></el-icon>
            <span class="card-title">修改密码</span>
        </div>
        </template>

        <el-form 
        ref="passwordFormRef" 
        :model="passwordForm" 
        :rules="passwordRules" 
        label-width="120px" 
        class="password-form"
        @keyup.enter="submitPasswordChange"
        >

        <!-- 新密码 -->
        <el-form-item label="新密码" prop="password">
            <el-input
            v-model="passwordForm.password"
            type="password"
            placeholder="请设置新的登录密码"
            show-password
            clearable
            :prefix-icon="Lock"
            />
        </el-form-item>

        <!-- 确认新密码 -->
        <el-form-item label="确认新密码" prop="confirmPassword">
            <el-input
            v-model="passwordForm.confirmPassword"
            type="password"
            placeholder="请再次输入新密码"
            show-password
            clearable
            :prefix-icon="Lock"
            />
            <div class="field-tip">
            请再次输入新密码以确保一致性
            </div>
        </el-form-item>

        <!-- 表单操作按钮 -->
        <div class="form-actions">
            <el-button 
            type="primary" 
            :loading="submitting" 
            @click="submitPasswordChange"
            class="submit-btn"
            native-type="button"
            :disabled="!isFormValid"
            >
            确认修改
            </el-button>
            <el-button native-type="button" @click="goBack">返回个人主页</el-button>
        </div>
        </el-form>
    </el-card>
    </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox, type FormInstance, type FormRules } from 'element-plus'
import { 
  Lock,
  User
} from '@element-plus/icons-vue'
import { useUserStore } from '@/stores/userStore'
import { UserRequest } from '@/axios/request'

const router = useRouter()
const userStore = useUserStore()
const passwordFormRef = ref<FormInstance>()

// 密码表单数据
const passwordForm = reactive({
  password: '',
  confirmPassword: ''
})

// 提交状态
const submitting = ref(false)

// 表单验证规则
const passwordRules: FormRules = {
  password: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' },
    { 
      trigger: 'blur'
    }
  ],
  confirmPassword: [
    { required: true, message: '请确认新密码', trigger: 'blur' },
    { 
      validator: (_, value, callback) => {
        if (value && value !== passwordForm.password) {
          callback(new Error('两次输入的密码不一致'))
        } else {
          callback()
        }
      },
      trigger: 'blur'
    }
  ]
}

// 表单是否有效
const isFormValid = computed(() => {
  return passwordForm.password && 
         passwordForm.confirmPassword &&
         passwordForm.password === passwordForm.confirmPassword
})

// 提交密码修改
const submitPasswordChange = async () => {
  if (!passwordFormRef.value) return
  
  try {
    // 验证表单
    await passwordFormRef.value.validate()
    
    submitting.value = true
    
    // 显示确认对话框
    await ElMessageBox.confirm(
      '确定要修改密码吗？修改后需要重新登录。',
      '确认修改',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )

    const res = await UserRequest.setPassword(passwordForm.password);
    if(res.code === 1){
      ElMessage.success('密码修改成功，请重新登录')
      // 清除用户信息，跳转到登录页
      userStore.clearData();
      router.push({name:'login'})
    }else{
        console.error(res.msg);
        ElMessage.error(res.msg);
    }
    
  } catch (error: any) {
    if (error !== 'cancel') {
      console.error('修改密码失败:', error)
      ElMessage.error(error.message || '修改密码失败，请稍后重试')
    }
  } finally {
    submitting.value = false
  }
}

// 返回个人信息中心
const goBack = () => {
  router.push('/personal')
}

</script>

<style scoped>
/* 左侧主区域 */
.password-main {
    width: 50%;
    margin: 90px auto;
}

.password-card {
  border-radius: 12px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
  overflow: hidden;
}

.card-header {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 4px 0;
}

.card-title {
  font-size: 1.2rem;
  font-weight: 600;
  color: #1e293b;
}

/* 表单样式 */
.password-form {
  padding: 8px 4px;
}

:deep(.el-form-item__label) {
  color: #64748b;
  font-weight: 500;
}

.field-tip {
  font-size: 12px;
  color: #94a3b8;
  margin-top: 4px;
}

/* 表单操作按钮 */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid #e2e8f0;
}

.submit-btn {
  background: linear-gradient(135deg, #7a9ce3 0%, #5a8ce0 100%);
  border: none;
  padding: 10px 24px;
  font-weight: 500;
}

.submit-btn:hover:not(:disabled) {
  background: linear-gradient(135deg, #6a8cd3 0%, #4a7cd0 100%);
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(90, 140, 224, 0.3);
}

.submit-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>