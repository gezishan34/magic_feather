from typing import List, Optional

from pydantic import BaseModel, ConfigDict


class UserDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    user_id: Optional[int] = None
    name: Optional[str] = None
    account: Optional[str] = None
    password: Optional[str] = None
    gender: Optional[int] = None
    user_rank: Optional[int] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    code: Optional[str] = None
    info: Optional[str] = None
    avatar: Optional[str] = None
    point: Optional[int] = None


class UserLoginDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    login_num: Optional[str] = None
    password: Optional[str] = None
    code: Optional[str] = None


class DirectoryDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    directory_id: Optional[int] = None
    user_id: Optional[int] = None
    name: Optional[str] = None


class DocumentDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    document_id: Optional[int] = None
    directory_id: Optional[int] = None
    data: Optional[str] = None
    name: Optional[str] = None
    label: Optional[str] = None
    is_cooperation: Optional[bool] = None
    is_collection: Optional[bool] = None


class DocumentQueryDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    user_id: Optional[int] = None
    directory_id: Optional[int] = None


class BatchDocumentDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    document_id_list: Optional[List[int]] = None
    directory_id: Optional[int] = None
    data: Optional[str] = None
    name: Optional[str] = None
    label: Optional[str] = None
    is_cooperation: Optional[bool] = None
    is_collection: Optional[bool] = None


class BatchOperDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    document_id_list: Optional[List[int]] = None
    directory_id_list: Optional[List[int]] = None


class EmailCodeDto(BaseModel):
    model_config = ConfigDict(extra="ignore")

    email: Optional[str] = None
    code: Optional[str] = None
