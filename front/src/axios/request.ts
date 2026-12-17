//请求方法API
import type { IDirectory, IDocument, IUser } from '@/check/types';
import Axios from './index';
import type { IBatchOper, ILoginForm, IRegisterForm, IResult } from './types';

//用户请求类
export class UserRequest {
    /**
     * 登录
     * @param lginForm
     * @returns
     */
    static async login(lginForm:ILoginForm):Promise<IResult>{
        try{
            const res:IResult = await Axios.post('/user/login',lginForm);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 邮箱验证码登录
     * @param email 邮箱
     * @param code 验证码
     * @returns
     */
    static async loginByEmailCode(email: string, code: string): Promise<IResult> {
        try {
            const res: IResult = await Axios.post('/user/loginByEmailCode', {
                login_num: email,
                code: code
            });
            return res;
        } catch (err) {
            console.error(err);
            throw err;
        }
    }

    /**
     * 注册账号
     * @param registerForm
     * @returns
     */
    static async register(registerForm:IRegisterForm):Promise<IResult>{
        try{
            const res:IResult = await Axios.post('/user/register',registerForm);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 获取用户信息
     * @param account 用户id，默认为当前登录者
     * @returns 
     */
    static async getUserInfo(account?:string):Promise<IResult>{
        try{
            const res:IResult = await Axios.get(`/user${account?`/${account}`:''}`);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }
    /**
     * 修改用户信息
     * @param updateForm 更新表单
     * @returns 
     */
    static async setUserInfo(updateForm:IUser):Promise<IResult>{
        try{
            const res:IResult = await Axios.put('/user',updateForm);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }
    /**
     * 修改密码
     * @param updatePasswordForm 更新密码表单
     * @returns 
     */
    static async setPassword(password:string):Promise<IResult>{
        try{
            const updatePasswordForm = {
                password
            };
            const res:IResult = await Axios.put('/user/updatePassword',updatePasswordForm);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }
}

//文件请求类
export class FileRequest {
    /**
     * 上传文件
     * @param file 文件
     * @returns 
     */
    static async uploadFile(file:File):Promise<IResult>{
        try{
            const formData = new FormData();
            // 添加文件到 FormData，参数名 "file" 与后端保持一致（关键）
            // 格式：formData.append("后端接收的参数名", 文件对象, [可选：文件名])
            formData.append("file", file);
            const res:IResult = await Axios.post('/file/upload',formData);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }
    /**
     * 删除文件
     * @param url 文件url
     * @returns 
     */
    static async delFile(url:string):Promise<IResult>{
        try{
            const res:IResult = await Axios.delete('/file/delete',{params:{url}});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }
}

//文档请求类
export class DocumentRequest {
    /**
     * 根据id获取文档信息
     * @param id 文档id
     * @returns 
     */
    static async getDocumentById(id:number):Promise<IResult>{
        try{
            const res:IResult = await Axios.get(`/document`,{params:{id}});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 添加文档
     * @param document 文档信息
     * @returns 
     */
    static async addDocument(document:Partial<IDocument>):Promise<IResult>{
        try{
            const res:IResult = await Axios.post('/document',document);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 根据id修改文档
     * @param document 文档信息
     * @returns 
     */
    static async setDocumentById(document:Partial<IDocument>):Promise<IResult>{
        try{
            const res:IResult = await Axios.put('/document',document);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 根据id列表批量修改文档
     * @param document 
     * @returns 
     */
    static async setDocumentByIds(document_id_list:number[], document:Partial<IDocument>):Promise<IResult>{
        try{
            const res:IResult = await Axios.put('/document/byIds',{document_id_list, ...document});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 修改当前登录用户文档
     * @param document 
     * @returns 
     */
    static async setDocumentByUserId(document:Partial<IDocument>):Promise<IResult>{
        try{
            const res:IResult = await Axios.put(`/document/byUserId`,document);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 更新保存文档数据
     * @param document_id 文档id
     * @param data 文档数据
     * @returns 
     */
    static async saveDocumentData(document_id:number, data:string):Promise<IResult>{
        return this.setDocumentById({document_id, data});
    }

   /**
    * 移动文档
    * @param document_id 文档id或id列表
    * @param directory_id 目标目录id
    * @param isAll 是否批量操作当前用户的所有文档
    * @returns 
    */
    static async moveDocment(document_id:number|number[], directory_id:number, isAll:boolean = false):Promise<IResult>{
        if(isAll){
            return this.setDocumentByUserId({directory_id});
        }
        if(Array.isArray(document_id)){
            return this.setDocumentByIds(document_id, {directory_id});
        }
        return this.setDocumentById({document_id, directory_id});
    }

    /**
     * 设置文档收藏状态
     * @param document_id 文档id
     * @param is_collection 是否收藏(默认收藏)
     * @param isAll 是否批量操作当前用户的所有文档
     * @returns 
     */
    static async setIsCollection(document_id:number|number[], is_collection:boolean = true, isAll:boolean = false):Promise<IResult>{
        if(isAll){
            return this.setDocumentByUserId({is_collection});
        }
        if(Array.isArray(document_id)){
            return this.setDocumentByIds(document_id, {is_collection});
        }
        return this.setDocumentById({document_id, is_collection});
    }

    /**
     * 设置文档协作状态
     * @param document_id 文档id
     * @param is_cooperation 是否协作(默认协作)
     * @param isAll 是否批量操作当前用户的所有文档
     * @returns 
     */
    static async setIsCooperation(document_id:number|number[], is_cooperation:boolean = true, isAll:boolean = false):Promise<IResult>{
        if(isAll){
            return this.setDocumentByUserId({is_cooperation});
        }
        if(Array.isArray(document_id)){
            return this.setDocumentByIds(document_id, {is_cooperation});
        }
        return this.setDocumentById({document_id, is_cooperation});
    }

    /**
     * 回收/删除文档
     * @param id 文档id
     * @returns 
     */
    static async delDocument(document_id:number|number[], isAll:boolean = false):Promise<IResult>{
        try{
            let urlNext = '';
            let document_id_list;
            if(isAll) urlNext = '/byUserId';
            else{
                if(Array.isArray(document_id)){
                    urlNext = '/byIds';
                    document_id_list = document_id;
                }
                else urlNext = `/${document_id}`;
            }
            const res:IResult = await Axios.delete(`/document${urlNext}`,{data:{document_id_list}});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

}

//目录请求类
export class DirectoryRequest {

    /**
     * 添加目录
     * @param directory 目录信息
     * @returns 
     */
    static async addDirectory(name:string):Promise<IResult>{
        try{
            const res:IResult = await Axios.post('/directory',{name});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 根据id修改目录
     * @param directory 目录信息
     * @returns 
     */
    static async setDirectory(directory:Partial<IDirectory>):Promise<IResult>{
        try{
            const res:IResult = await Axios.put('/directory',directory);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 
     * 根据id删除目录
     * @param id 目录id
     * @returns 
     */
    static async deleteDirectory(id:number):Promise<IResult>{
        try{
            const res:IResult = await Axios.delete(`/directory/${id}`);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }
}

//资源请求类
export class ResourceRequest {

    /**
     * 查询当前登录用户的所有资源
     * @returns 
     */
    static async getResource(isRecycle:boolean = false):Promise<IResult>{
        try{
            const res:IResult = await Axios.get('/resource/byUser',{params:{isRecycle}});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 重命名资源（文档/目录）
     * @param id 资源id
     * @param name 新名称
     * @param isDocument 是否为文档
     * @returns 
     */
    static async renameById(id:number, name:string, isDocument:boolean = true):Promise<IResult>{
        if(isDocument){
            const document = {
                document_id: id,
                name
            }
            return DocumentRequest.setDocumentById(document);
        }else{
            const directory = {
                directory_id: id,
                name
            }
            return DirectoryRequest.setDirectory(directory);
        }
    }

    /**
     * 
     * 根据id删除文档/目录（仅标记为已删除）
     * @param id 资源id
     * @param isDocument 是否为文档
     * @returns 
     */
    static async delById(id:number, isDocument:boolean = true):Promise<IResult>{
        try{
            let url = isDocument ? '/document' : '/directory';
            const res:IResult = await Axios.delete(`${url}/${id}`);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 根据id恢复文档/目录
     * @param id 资源id
     * @param isDocument 是否为文档
     * @returns 
     */
    static async recoverById(id:number, isDocument:boolean = true):Promise<IResult>{
        try{
            let url = isDocument ? '/document' : '/directory';
            const res:IResult = await Axios.put(`${url}/recoverById`,null,{params:{id}});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 根据id集合批量恢复资源（文档/目录）
     * @param ids 资源id列表
     * @returns 
     */
    static async recoverByIds(ids:IBatchOper):Promise<IResult>{
        try{
            const res:IResult = await Axios.put('/resource/recoverByIds',ids);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 根据用户id恢复所有已删除资源（文档/目录）
     * @param id 用户id(可选，默认是当前用户)
     * @returns 
     */
    static async recoverByUserId(id?: number):Promise<IResult>{
        try{
            const res:IResult = await Axios.put(`/resource/recoverByUserId${id==undefined?'':`?id=${id}`}`);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }

    /**
     * 根据id集合批量删除已回收资源（文档/目录）
     * @param ids 资源id列表
     * @returns 
     */
    static async delEntireByIds(ids:IBatchOper):Promise<IResult>{
        try{
            const res:IResult = await Axios.delete('/resource/deleteEntireByIds',{data:ids});
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }
    
    /**
     * 根据用户id删除所有已删除资源（文档/目录）
     * @param id 用户id(可选，默认是当前用户)
     * @returns
     */
    static async delEntireByUserId(id?: number):Promise<IResult>{
        try{
            const res:IResult = await Axios.delete(`/resource/deleteEntireByUserId${id==undefined?'':`?id=${id}`}`);
            return res;
        }catch(err){
            console.error(err);
            throw err;
        }
    }


}

//邮件请求类
export class MailRequest {
    /**
     * 发送邮箱验证码
     * @param email 邮箱地址
     * @returns
     */
    static async sendCode(email: string): Promise<IResult> {
        try {
            const res: IResult = await Axios.post('/mail/sendCode', { email });
            return res;
        } catch (err) {
            console.error(err);
            throw err;
        }
    }

    /**
     * 验证邮箱验证码
     * @param email 邮箱地址
     * @param code 验证码
     * @returns
     */
    static async verifyCode(email: string, code: string): Promise<IResult> {
        try {
            const res: IResult = await Axios.post('/mail/verifyCode', { email, code });
            return res;
        } catch (err) {
            console.error(err);
            throw err;
        }
    }
}