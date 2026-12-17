class RedisConstant:
    USER_KEY = "magicFeather:user:"
    EMAIL_CODE_KEY = "magicFeather:email:code:"


class ExceptionCell:
    UNKNOWN_ERROR = (-100, "未知错误")
    PASSWORD_ERROR = (-101, "密码错误")
    PARAMETER_ERROR = (-102, "参数错误")
    USER_NOT_FOUND = (-200, "用户不存在")
    ACCOUNT_NOT_FOUND = (-201, "账号不存在")
    GET_NOT_FOUND = (-202, "获取目标不存在")
    UPDATE_NOT_FOUND = (-203, "修改目标不存在")
    DELETE_NOT_FOUND = (-204, "删除目标不存在")
    TOKEN_ILL = (-300, "令牌非法")
    PASSWORD_ILL = (-301, "密码非法")
    NAME_ILL = (-302, "昵称非法")
    REPETITION = (-303, "重复")
    RESOURCE_GET_FAILED = (-400, "资源获取失败")
    RESOURCE_POST_FAILED = (-401, "资源上传失败")
    RESOURCE_PUT_FAILED = (-402, "资源修改失败")
    RESOURCE_DELETE_FAILED = (-402, "资源删除失败")
