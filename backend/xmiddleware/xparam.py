# coding:utf-8
"""
请求参数处理中间件
将请求参数保存到session中供后续使用
"""

import json


class Xparam:
    """请求参数处理中间件"""
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # 在视图函数处理前执行
        if request.method in ["POST", "GET"]:
            req_dict = {}
            
            # 获取GET参数
            if request.method == "GET":
                req_dict = dict(request.GET)
            
            # 获取POST参数
            elif request.method == "POST":
                # 尝试解析JSON
                if request.content_type and 'application/json' in request.content_type:
                    try:
                        req_dict = json.loads(request.body.decode('utf-8'))
                    except:
                        req_dict = dict(request.POST)
                else:
                    req_dict = dict(request.POST)
            
            # 处理文件上传 - 不保存文件对象到session，避免JSON序列化错误
            if request.FILES:
                # 只保存文件名，不保存文件对象
                req_dict['file_name'] = request.FILES.get('file').name if request.FILES.get('file') else None
            
            # 将参数转换为单层字典（去除列表包装）
            for k, v in list(req_dict.items()):
                if isinstance(v, list) and len(v) == 1:
                    req_dict[k] = v[0]
            
            # 过滤掉不能序列化的对象
            req_dict_clean = {}
            for k, v in req_dict.items():
                # 跳过文件对象、字节流等不可序列化的类型
                if hasattr(v, 'read') or hasattr(v, 'chunks') or isinstance(v, bytes):
                    continue
                req_dict_clean[k] = v
            
            request.session["req_dict"] = req_dict_clean
        
        response = self.get_response(request)
        
        # 在视图函数处理后执行
        return response
