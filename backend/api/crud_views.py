# coding:utf-8
"""
通用CRUD视图 - 为所有模型提供标准的增删改查接口
"""
from django.http import JsonResponse
from api import models
from util.codes import *
import util.message as mes


def get_model_by_tablename(tablename):
    """
    根据表名获取模型类
    """
    model_map = {
        'users': models.Users,
        'yonghu': models.yonghu,
        'qihoushuju': models.qihoushuju,
        'newstype': models.newstype,
        'news': models.news,
        'storeup': models.storeup,
        'config': models.Config,
        'soil': models.Soil,
        'seed': models.Seed,
    }
    return model_map.get(tablename.lower())


def register(request, tablename):
    """注册接口"""
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        model = get_model_by_tablename(tablename)
        
        if model is None:
            msg['code'] = crud_error_code
            msg['msg'] = '表不存在'
            return JsonResponse(msg)
        
        # 创建模型实例用于调用方法
        model_instance = model()
        error = model_instance.createbyreq(model, req_dict)
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def login(request, tablename):
    """登录接口"""
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        model = get_model_by_tablename(tablename)
        
        if model is None:
            msg['code'] = crud_error_code
            msg['msg'] = '表不存在'
            return JsonResponse(msg)
        
        # 创建模型实例用于调用方法
        model_instance = model()
        # 查询用户
        datas = model_instance.getbyparams(model, req_dict)
        if not datas:
            msg['code'] = password_error_code
            msg['msg'] = mes.password_error_code
            return JsonResponse(msg)
        
        # 生成token（使用时间戳+用户ID）
        import time
        import hashlib
        token_str = f"{datas[0].get('id')}_{tablename}_{int(time.time())}"
        token = hashlib.md5(token_str.encode()).hexdigest()
        
        # 设置session
        request.session['params'] = {
            'id': datas[0].get('id'),
            'tablename': tablename
        }
        request.session['tablename'] = tablename
        
        # 返回token和用户信息
        msg['token'] = token
        msg['data'] = {
            'id': datas[0].get('id'),
            'tablename': tablename
        }
        return JsonResponse(msg)


def logout(request, tablename):
    """退出登录"""
    if request.method in ["POST", "GET"]:
        msg = {"msg": "退出成功", "code": 0}
        return JsonResponse(msg)


def reset_pass(request, tablename):
    """重置密码"""
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        model = get_model_by_tablename(tablename)
        
        # 创建模型实例用于调用方法
        model_instance = model()
        # 更新密码
        error = model_instance.updatebyparams(model, req_dict)
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def session(request, tablename):
    """获取session信息"""
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = {"id": request.session.get('params').get("id")}
        model = get_model_by_tablename(tablename)
        # 创建模型实例用于调用方法
        model_instance = model()
        msg['data'] = model_instance.getbyparams(model, req_dict)[0]
        return JsonResponse(msg)


def page(request, tablename):
    """分页查询"""
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,
               "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get("req_dict")
        # 如果session中没有req_dict，从GET参数获取
        if not req_dict:
            # 将QueryDict转换为普通字典，处理列表值
            req_dict = {}
            for key in request.GET:
                value = request.GET.get(key)
                req_dict[key] = value
        
        model = get_model_by_tablename(tablename)
        
        if model:
            # 创建模型实例用于调用方法
            model_instance = model()
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize'] = model_instance.page(model, req_dict)
        
        return JsonResponse(msg)


def list_view(request, tablename):
    """列表查询"""
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,
               "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get("req_dict")
        # 如果session中没有req_dict，从GET参数获取
        if not req_dict:
            # 将QueryDict转换为普通字典，处理列表值
            req_dict = {}
            for key in request.GET:
                value = request.GET.get(key)
                req_dict[key] = value
        
        model = get_model_by_tablename(tablename)
        
        if model:
            # 创建模型实例用于调用方法
            model_instance = model()
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize'] = model_instance.page(model, req_dict)
        
        return JsonResponse(msg)


def save(request, tablename):
    """新增记录"""
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        model = get_model_by_tablename(tablename)
        
        if model:
            # 创建模型实例用于调用方法
            model_instance = model()
            error = model_instance.createbyreq(model, req_dict)
            if error is not None:
                msg['code'] = crud_error_code
                msg['msg'] = error
        
        return JsonResponse(msg)


def info(request, tablename, id_):
    """获取详情"""
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        model = get_model_by_tablename(tablename)
        
        if model:
            # 创建模型实例用于调用方法
            model_instance = model()
            data = model_instance.getbyid(model, int(id_))
            if len(data) > 0:
                msg['data'] = data[0]
        
        return JsonResponse(msg)


def update(request, tablename):
    """更新记录"""
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        model = get_model_by_tablename(tablename)
        
        if model:
            # 创建模型实例用于调用方法
            model_instance = model()
            error = model_instance.updatebyparams(model, req_dict)
            if error is not None:
                msg['code'] = crud_error_code
                msg['msg'] = error
        
        return JsonResponse(msg)


def delete(request, tablename):
    """删除记录"""
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        
        # 如果session中没有req_dict，尝试从POST/GET参数获取
        if not req_dict:
            if request.method == "POST":
                import json
                if request.content_type and 'application/json' in request.content_type:
                    try:
                        req_dict = json.loads(request.body.decode('utf-8'))
                    except:
                        req_dict = {}
                else:
                    req_dict = dict(request.POST)
                    # 处理单元素列表
                    for k, v in list(req_dict.items()):
                        if isinstance(v, list) and len(v) == 1:
                            req_dict[k] = v[0]
            else:
                req_dict = dict(request.GET)
                # 处理单元素列表
                for k, v in list(req_dict.items()):
                    if isinstance(v, list) and len(v) == 1:
                        req_dict[k] = v[0]
        
        model = get_model_by_tablename(tablename)
        
        if model:
            # 获取ids参数，确保是列表格式
            ids = req_dict.get("ids")
            if ids is None:
                msg['code'] = crud_error_code
                msg['msg'] = '缺少ids参数'
                return JsonResponse(msg)
            
            # 如果ids是单个值，转换为列表
            if not isinstance(ids, list):
                ids = [ids]
            
            # 将ids中的元素转换为整数
            try:
                ids = [int(id_) for id_ in ids]
            except (ValueError, TypeError) as e:
                msg['code'] = crud_error_code
                msg['msg'] = 'ids格式错误'
                return JsonResponse(msg)
            
            # 创建模型实例用于调用方法
            model_instance = model()
            error = model_instance.deletes(model, ids)
            if error is not None:
                msg['code'] = crud_error_code
                msg['msg'] = str(error)
        
        return JsonResponse(msg)
