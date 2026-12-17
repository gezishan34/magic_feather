// src/router/index.ts
import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router';
import Editor from '../route_view/Editor.vue'; // 绘图编辑器页面
import Home from '../route_view/Home.vue'; // 主页
import Login from '../route_view/entranceChild/Login.vue'; // 登录页面
import Register from '../route_view/entranceChild/Register.vue';
import Entrance from '../route_view/Entrance.vue';
import Profile from '@/route_view/Profile.vue';
import Personal from '@/route_view/Personal.vue';
import UpdatePassword from '@/route_view/UpdatePassword.vue';
import Recycle from '@/route_view/Recycle.vue';

// 定义路由规则
const routes: Array<RouteRecordRaw> = [
  {
    path: '/',          // 根路径指向主页
    name: 'home',
    component: Home
  },
  {
    path: '/editor',    
    name: 'editor',
    component: Editor
  },
  {
    path: '/profile',    
    name: 'profile',
    component: Profile
  },
  {
    path: '/personal',    
    name: 'personal',
    component: Personal
  },
  {
    path: '/updatePassword',    
    name: 'updatePassword',
    component: UpdatePassword
  },
  {
    path: '/recycle',    
    name: 'recycle',
    component: Recycle
  },
  {
    path: '/entrance',    
    name: 'entrance',
    component: Entrance,
    children: [
      {
        path: '/entrance/login',    
        name: 'login',
        component: Login
      },
      {
        path: '/entrance/register',    
        name: 'register',
        component: Register
      }
    ]
  },
];

// 创建路由实例
const router = createRouter({
  history: createWebHistory('/'), // 适配Vite的环境变量
  routes
});

// 增加路由错误捕获，定位挂载失败原因
router.onError((err) => {
  console.error('路由初始化失败：', err);
});

export default router;