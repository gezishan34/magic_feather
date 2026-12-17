class BusinessException(Exception):
    def __init__(self, code: int, message: str, context: str = None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.context = context


def biz_error(cell, context=None):
    """根据 ExceptionCell(code, message) 元组构造业务异常。"""
    return BusinessException(cell[0], cell[1], context)
