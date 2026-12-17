import type { IResult } from "@/axios/types";
import router from "@/router";
import { useUserStore } from "@/stores/userStore";
import { ElLoading, ElMessage, ElMessageBox } from "element-plus";
import { useRouter } from "vue-router";

export class HintUtil{
    private static loading: any = null;
    private static isTokenLosing = false;  //添加锁标识，防止重复触发弹窗

    static showLoading(text: string = '数据加载中，请稍候...'){  //加载中
        if(this.loading){
            this.loading.close();
        }
        this.loading = ElLoading.service({
            lock: true, // 锁定屏幕滚动
            text: text, // 加载提示文本
            background: 'rgba(0, 0, 0, 0.5)' // 遮罩层背景色
        });
    }
    static closeLoading(){  //关闭加载中
        if(this.loading){
            this.loading.close();
            this.loading = null;
        }
    }
    static undone(){  //未完成
        ElMessageBox.confirm(
            `功能开发中,敬请期待`,
            '',
            {
                confirmButtonText: '确定',
                cancelButtonText: '取消',
                type: 'warning'
            }
        )
    }

    static errorInfo(result: IResult){  //错误提示
        ElMessage.error(result.context || result.msg);
    }

    static async tokenLose(){  //token过期
        if (this.isTokenLosing) return;
        this.isTokenLosing = true;

        try {
            // 1. 清空用户数据（保持你的原有逻辑）
            useUserStore().clearData();

            // 2. 弹出确认框（保持你的原有逻辑）
            await ElMessageBox.confirm(
                `登录过期,是否重新登录?`,
                '',
                {
                    confirmButtonText: '确定',
                    cancelButtonText: '取消',
                    type: 'warning'
                }
            );
            
            router.replace({name:'login'})

        }catch(err){
            // 取消登录的逻辑（可留空，保持原有逻辑）
        } finally {
            // 解锁：无论确认/取消，都释放锁，允许下次正常触发
            this.isTokenLosing = false;
        }
    }
    
}