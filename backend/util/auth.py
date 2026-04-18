# coding:utf-8
"""
认证工具类
"""
from django.http import JsonResponse
from util.codes import *
import util.message as mes
import time


class Auth:
    """认证类"""
    
    @staticmethod
    def authenticate(auth, model, req_dict):
        """
        认证登录
        :param auth: Auth对象
        :param model: 模型类
        :param req_dict: 请求参数
        :return: JsonResponse
        """
        msg = {'code': normal_code, 'msg': mes.normal_code, 'data': {}}
        
        # 查询用户
        datas = model.getbyparams(model, model, req_dict)
        
        if len(datas) < 1:
            msg['code'] = username_error_code
            msg['msg'] = mes.username_error_code
            return JsonResponse(msg)
        
        # 验证密码
        if datas[0].get('mima') != str(req_dict.get('mima')):
            msg['code'] = password_error_code
            msg['msg'] = mes.password_error_code
            return JsonResponse(msg)
        
        # 登录成功，设置session
        from django.http import HttpRequest
        request = auth.get_request()
        
        params = {
            'id': datas[0].get('id'),
            'username': datas[0].get(model.__loginUserColumn__ if hasattr(model, '__loginUserColumn__') else 'username'),
        }
        
        request.session['params'] = params
        request.session['tablename'] = model.__tablename__
        
        msg['data'] = params
        return JsonResponse(msg)
    
    @staticmethod
    def get_request():
        """获取当前请求"""
        from threadlocals import get_current_request
        return get_current_request()
