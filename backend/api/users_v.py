# coding:utf-8
"""
用户视图 - users_v.py
"""
from django.http import JsonResponse
from api.models import Users
from util.codes import *
from util import auth
import util.message as mes


def users_login(request):
    """
    管理员登录
    """
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        if req_dict.get('role') is not None:
            del req_dict['role']
        
        # 查询用户
        datas = Users.getbyparams(Users, Users, req_dict)
        if not datas:
            msg['code'] = password_error_code
            msg['msg'] = mes.password_error_code
            return JsonResponse(msg)

        req_dict['id'] = datas[0].get('id')
        return auth.Auth.authenticate(auth.Auth, Users, req_dict)


def users_register(request):
    """
    管理员注册
    """
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")

        error = Users.createbyreq(Users, Users, req_dict)
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def users_session(request):
    """
    获取session信息
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = {"id": request.session.get('params').get("id")}
        msg['data'] = Users.getbyparams(Users, Users, req_dict)[0]
        return JsonResponse(msg)


def users_logout(request):
    """
    退出登录
    """
    if request.method in ["POST", "GET"]:
        msg = {
            "msg": "退出成功",
            "code": 0
        }
        return JsonResponse(msg)


def users_page(request):
    """
    分页查询
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,
               "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get("req_dict")
        tablename = request.session.get("tablename")
        
        if tablename == "users":
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize'] = Users.page(Users, Users, req_dict)
        else:
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize'] = [], 1, 0, 0, 10
        
        return JsonResponse(msg)


def users_info(request, id_):
    """
    获取用户信息
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        data = Users.getbyid(Users, int(id_))
        if len(data) > 0:
            msg['data'] = data[0]
        return JsonResponse(msg)


def users_save(request):
    """
    新增用户
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        req_dict['role'] = '管理员'
        error = Users.createbyreq(Users, Users, req_dict)
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def users_update(request):
    """
    更新用户
    """
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        if req_dict.get("mima") and req_dict.get("password"):
            if "mima" not in Users.getallcolumn(Users):
                del req_dict["mima"]
            if "password" not in Users.getallcolumn(Users):
                del req_dict["password"]
        
        error = Users.updatebyparams(Users, Users, req_dict)
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def users_delete(request):
    """
    删除用户
    """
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
        
        error = Users.deletes(Users, ids)
        if error is not None:
            msg['code'] = crud_error_code
            msg['msg'] = str(error)
        return JsonResponse(msg)
