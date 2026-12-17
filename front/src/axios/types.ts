
export interface IResult {
    code:number;
    data:any;
    msg:string;
    context:string;
}

export interface ILoginForm {
    login_num:string;
    password:string;
};

export interface IRegisterForm {
    name:string;
    password:string;
    gender:number;
    phone:string;
    email:string;
    code:string;
};

export interface IBatchOper {
    directory_id_list?: number[];
    document_id_list?: number[];
}