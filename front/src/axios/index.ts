import { HintUtil } from '@/utils/hintUtil';
import axios from 'axios';
import { ElMessage } from 'element-plus';
const prodhost = 'http://www.gezishan.top:8080';
// const prodhost = 'http://120.26.126.160:8080';
const localhost='http://localhost:8080';


const Axios = axios.create({
    baseURL:localhost,  //基础请求路径
    timeout: 30000,  //最大请求超时时间：30秒
    headers: {}  //请求头
})

//请求拦截器，配置请求前的动作
Axios.interceptors.request.use(config=>{
    const token:string|null = localStorage.getItem('token');  //获取本地的token
    if(token){
        config.headers['token']=token;
    }
    return config;
},err=>{
    return Promise.reject(err);
})

//响应拦截器，对响应的数据做预处理
Axios.interceptors.response.use(response=>{  //2XX范围内的响应都会触发该函数
    if(response.data.code === -300){  //-300表示令牌解析失败，需要重新登录
        HintUtil.tokenLose();
        HintUtil.closeLoading();
        return Promise.reject(new Error('Token失效'));
    }
    return response.data;
},err=>{  //超出2XX范围的响应都会触发该函数
    console.error('Axios响应错误:', err);
    if(err.response === undefined){
        ElMessage.error("网络错误，请稍后重试！");
        HintUtil.closeLoading();
        return Promise.reject(err);  
    }
    if(err.response.status === 401){  //401表示未授权，需要重新登录
        HintUtil.tokenLose();
        HintUtil.closeLoading();
        return Promise.reject(err);  
    }
    return Promise.reject(err);
})

export default Axios
