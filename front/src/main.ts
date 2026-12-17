import { createApp } from 'vue'
import { injectSvgSprite } from '@/icons/injectSprite'
import './style.css'
import App from './App.vue'

injectSvgSprite()
import router from './router/index.ts' // 引入路由
import { createPinia } from 'pinia'  //引入Pinia
import { ElMessage, ElMessageBox, ElLoading } from 'element-plus'
import 'element-plus/es/components/message-box/style/css' // 单独引入 MessageBox 样式
import 'element-plus/es/components/message/style/css' // 单独引入 Message 样式
import 'element-plus/es/components/loading/style/css' // 单独引入 Loading 样式
import { useUserStore } from '@/stores/userStore'


const app = createApp(App)
app.use(createPinia())
const userStore = useUserStore();

// 页面刷新后重新加载用户信息
window.addEventListener('load', async () => {
  await userStore.loadUserFromStorage();
});

app.use(router)
app.provide('ElMessage', ElMessage)
app.provide('ElMessageBox', ElMessageBox)
app.provide('ElLoading', ElLoading)
app.mount('#app')

