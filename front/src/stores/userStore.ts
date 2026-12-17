import { defineStore } from 'pinia'
import { reactive, ref, toRaw } from 'vue'
import type { IUser } from '@/check/types' // 可定义用户类型
import { UserRequest } from '@/axios/request';
import { ObjectUtils } from '@/utils/objectUtil';
import { ca } from 'element-plus/es/locales.mjs';

// 定义并导出名为 'user' 的 store
export const useUserStore = defineStore('user', () => {
  // 1. 状态数据
  const defaultUserInfo: IUser = {
    user_id: NaN,  //用户ID
    account: '',  //账号
    name: '',  //昵称
    gender: NaN,  //性别：0女、1男
    user_rank: NaN,  //级别：0普通、1VIP、2SVIP
    phone: '',  //手机号
    email: '',  //邮箱
    info: '',  //其他信息（个人介绍）
    avatar: '',  //头像
    point: NaN,  //积分
    create_date: '',  //创建时间
    update_date: '',  //更新时间
  }
  const userInfo = reactive<IUser>({...defaultUserInfo})  //用户信息
  const isLoggedIn = ref(false);  //登录状态

  //更新本地数据
  const updateLoacalDate = async (token: string) => {
    localStorage.setItem('token', token);
    try{
      loadUserFromStorage();
    }catch(err){
      console.error(err);
      throw err;
    }
  }

  //用户数据本地清除动作
  const clearData = () => {
    Object.assign(userInfo, {...defaultUserInfo});
    localStorage.removeItem('token');
    isLoggedIn.value = false;
  }

  //加载动作
  const loadUserFromStorage = async () => {
    if(!localStorage.getItem('token')){  //没有本地令牌，直接退出
      return;
    }
    try{
      const res = await UserRequest.getUserInfo();
      if (res.code == 1){
        isLoggedIn.value = true;
        ObjectUtils.assignUpdate(defaultUserInfo, res.data);
        ObjectUtils.assignUpdate(userInfo, res.data);
      }else{
        console.error(res.msg);
      }
    }catch(err){
      console.error(err);
      throw err;
    }
    
  }

  // 返回所有需要暴露的属性和方法
  return {
    defaultUserInfo,
    userInfo,
    isLoggedIn,
    updateLoacalDate,
    clearData,
    loadUserFromStorage
  }
})