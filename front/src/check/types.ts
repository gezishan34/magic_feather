//用户信息
export interface IUser {
    user_id: number;  //用户ID
    account: string;  //账号
    name: string;  //昵称
    gender: number;  //性别：0女、1男
    user_rank: number;  //级别：0普通、1VIP、2SVIP
    phone: string;  //手机号
    email: string;  //邮箱
    info: string;  //其他信息（个人介绍）
    avatar: string;  //头像
    point: number;  //积分
    create_date: string;  //创建时间
    update_date: string;  //更新时间
}

//文档信息
export interface IDocument {
    document_id: number;  //文档ID
    name: string;  //文档名称
    data: string;  //文档内容
    size: number;  //文档大小
    directory_id: number;  //目录ID
    label: string;  //文档标签
    is_cooperation: boolean;  //是否协作
    is_collection: boolean;  //是否收藏
    create_date: string;  //创建时间
    update_date: string;  //更新时间
}

//目录信息
export interface IDirectory {
    directory_id: number;  //目录ID
    name: string;  //目录名称
    count: number;  //文档数量
    create_date: string;  //创建时间
    update_date: string;  //更新时间
}

//文件夹信息
export interface IDocuments {
    document_list: IDocument[];  //文档列表
    directory: IDirectory;  //目录信息
}

//资源信息
export interface IResource {
    documents_list: IDocuments[];  //文件夹列表
    document_list: IDocument[];  //文档列表
    size: number;  //文档数量
}

// 支持的导出文件格式类型
export enum ExportFormat {
    PNG = 'image/png',
    SVG = 'image/svg+xml',
    JPEG = 'image/jpeg',
    JSON = 'json'
}


