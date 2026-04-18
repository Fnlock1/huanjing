# coding:utf-8
"""
基础模型类 - 提供通用的CRUD操作方法
"""

import copy, re, time
import logging as log
from django.db import models
from django.forms.models import model_to_dict
from django.core.paginator import Paginator
from django.db.models import ProtectedError, Sum, Max, Min, Avg, Count
from django.db.models import Q


class BaseModel(models.Model):
    """基础模型类"""
    
    class Meta:
        abstract = True

    def __Retrieve(self, model):
        """获取所有数据"""
        datas = model.objects.all()
        return self.to_list(datas, model)

    def retrieve(self, model):
        """获取所有数据并格式化时间"""
        datas = self.__Retrieve(model)
        for i in datas:
            addtime = i.get("addtime")
            if addtime:
                addtime = str(addtime)[:19].replace("T", " ")
                i["addtime"] = addtime
        return datas

    def __Page(self, model, params, request, q):
        """
        分页查询
        page: 当前页
        limit: 每页数量
        sort: 排序字段
        order: asc/desc
        """
        start_time = end_time = None
        between_str = ''
        paramss = copy.deepcopy(params)
        
        for k, v in paramss.items():
            if k[-5:] == 'start':
                start_time = copy.deepcopy(v)
                between_str = '.filter({}__range=[start_time, end_time])'.format(copy.deepcopy(k[:-5]))
                del params[k]
            if k[-3:] == 'end':
                end_time = copy.deepcopy(v)
                del params[k]

        sort = copy.deepcopy(params.get('sort'))
        if sort is None:
            sort = 'id'
        order = copy.deepcopy(params.get('order'))
        page = copy.deepcopy(params.get('page')) if params.get('page') != None else 1
        limit = copy.deepcopy(params.get('limit')) if params.get('limit') != None else 666
        
        try:
            del params['sort']
        except:
            pass
        try:
            del params['order']
        except:
            pass
        try:
            del params['page']
        except:
            pass
        try:
            del params['limit']
        except:
            pass

        try:
            __sort__ = model.__sort__
        except:
            __sort__ = None

        # 模糊搜索
        fuzzy_key, fuzzy_val, contain_str = None, None, ''
        condition = {}
        for k, v in params.items():
            if "%" in str(v):
                fuzzy_key = copy.deepcopy(k)
                fuzzy_val = copy.deepcopy(v)
                fuzzy_val = fuzzy_val.replace("%", "")
                if fuzzy_key != None:
                    contain_str += '.filter({}__icontains="{}")'.format(fuzzy_key, fuzzy_val)
            else:
                if copy.deepcopy(v) is not None and copy.deepcopy(v) != "":
                    condition[copy.deepcopy(k)] = copy.deepcopy(v)

        # 排序
        order_by_str = ''
        if sort != None or __sort__ != None:
            if sort == None:
                sort = __sort__
            order_sort_list = [None] * len(sort.split(","))
            for index, value in enumerate(sort.split(",")):
                if order != None and order.split(",")[index] == 'desc':
                    order_sort_list[index] = "'-{}'".format(value)
                else:
                    order_sort_list[index] = "'{}'".format(value)
            order_sort_str = ",".join(order_sort_list)
            order_by_str = '.order_by({})'.format(order_sort_str)

        datas = eval('''model.objects.filter(**condition).filter(q){}{}{}.all()'''.format(
            contain_str, between_str, order_by_str))
        
        p = Paginator(datas, int(limit))
        try:
            p2 = p.page(int(page))
            datas = p2.object_list
        except:
            datas = []
        pages = p.num_pages

        try:
            newData = self.to_list(datas, model)
        except Exception as e:
            print(Exception, ":", e)
            newData = []

        total = p.count

        # 处理时间字段
        filed_list = []
        from django.apps import apps
        modelobj = apps.get_model('api', model.__tablename__)
        for field in modelobj._meta.fields:
            if 'DateTimeField' in type(field).__name__:
                filed_list.append(field.name)

        for index, i in enumerate(newData):
            for k, v in i.items():
                if k in filed_list:
                    newData[index][k] = str(v)[:19]

        return newData, page, pages, total, limit

    def page(self, model, params, request={}, q=Q()):
        """分页查询接口"""
        return self.__Page(model, params, request, q)

    def __GetByColumn(self, model, columnName, new_params):
        """获取某列的去重数据"""
        datas = model.objects.values(columnName).filter(**new_params).all()
        data_set = set()
        for i in datas:
            data_set.add(i.get(columnName))
        return list(data_set)

    def getbyColumn(self, model, columnName, new_params):
        """获取某表的某个字段的内容列表，去重"""
        return self.__GetByColumn(self, model, columnName, new_params)

    def __CreateByReq(self, model, params):
        """根据请求参数创建记录"""
        if model.__tablename__ != 'users':
            params['id'] = int(float(time.time()) * 1000)

        # 类型转换
        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "bigintegerfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list:
                try:
                    params[k] = int(v)
                except:
                    params[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "integerfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list:
                try:
                    params[k] = int(v)
                except:
                    params[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "floatfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list:
                try:
                    params[k] = float(v)
                except:
                    params[k] = 0.0

        column_list = []
        for col in model._meta.fields:
            if 'char' in str(col.get_internal_type()).lower():
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list and v == '':
                params[k] = ""

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() in ["datetimefield", "datefield"]:
                column_list.append(col.name)
        params_ = copy.deepcopy(params)
        for k, v in params_.items():
            if k in column_list and v == '':
                del params[k]

        # 处理必填字段
        column_list = []
        for col in model._meta.fields:
            column_list.append(col.name)
        paramss = {}
        for k, v in params.items():
            if k in column_list:
                paramss[k] = v
        
        m = model(**paramss)
        try:
            ret = m.save()
            log.info("ret========>{}".format(ret))
            return None
        except Exception as e:
            return "{}:{}".format(Exception, e)

    def createbyreq(self, model, params):
        """根据请求参数创建记录"""
        return self.__CreateByReq(model, params)

    def __GetById(self, model, id):
        """根据id获取数据"""
        data = model.objects.filter(id=id).all()
        return self.to_list(data, model)

    def getbyid(self, model, id):
        """根据id获取数据"""
        return self.__GetById(model, id)

    def __GetByParams(self, model, params):
        """根据参数查询数据"""
        try:
            __loginUser__ = model.__loginUser__
        except:
            __loginUser__ = None

        if __loginUser__ != None and __loginUser__ != 'username':
            if params.get('username'):
                params[model.__loginUser__] = copy.deepcopy(params.get('username'))
                del params['username']
        
        if model.__tablename__ != 'users':
            if params.get('password'):
                params['mima'] = copy.deepcopy(params.get('password'))

        # 过滤有效参数
        paramss = {}
        columnList = self.getallcolumn(model)
        for k, v in params.items():
            if k in columnList:
                paramss[k] = v

        datas_ = model.objects.filter(**paramss).all()
        return self.to_list(datas_, model)

    def getbyparams(self, model, params):
        """根据参数查询数据"""
        return self.__GetByParams(model, params)

    def __UpdateByParams(self, model, params):
        """根据参数更新记录"""
        id_ = copy.deepcopy(params['id'])
        del params['id']

        column_list = self.getallcolumn(model)
        newParams = {}
        for k, v in params.items():
            if k in column_list:
                ret1 = re.findall("\d{4}-\d{2}-\d{2}", str(v))
                ret2 = re.findall("\d{2}:\d{2}:\d{2}", str(v))
                if len(ret1) > 0 and len(ret2) > 0:
                    newParams[k] = "{} {}".format(ret1[0], ret2[0])
                else:
                    newParams[k] = v

        # 类型转换
        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "bigintegerfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = int(v)
                except:
                    newParams[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "integerfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = int(v)
                except:
                    newParams[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "floatfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = float(v)
                except:
                    newParams[k] = 0.0

        column_list = []
        for col in model._meta.fields:
            if 'char' in str(col.get_internal_type()).lower():
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list and v == '':
                newParams[k] = ""

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() in ["datetimefield", "datefield"]:
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list and v == '':
                newParams[k] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time()))

        column_list = []
        for col in model._meta.fields:
            column_list.append(col.name)
        paramss = {}
        for k, v in newParams.items():
            if k in column_list:
                paramss[k] = v
        
        try:
            model.objects.filter(id=int(id_)).update(**paramss)
            return None
        except Exception as e:
            print(Exception, ":", e)
            return e

    def updatebyparams(self, model, params):
        """根据参数更新记录"""
        return self.__UpdateByParams(model, params)

    def __Deletes(self, model, ids: list):
        """删除记录"""
        if not ids:
            return 'ids参数不能为空'
        
        try:
            # 确保ids是整数列表
            ids = [int(id_) for id_ in ids]
            
            # 执行删除
            deleted_count, _ = model.objects.filter(id__in=ids).delete()
            log.info(f"删除成功: model={model.__tablename__}, ids={ids}, deleted={deleted_count}")
            return None
        except Exception as e:
            log.error(f"删除失败: model={model.__tablename__}, ids={ids}, error={str(e)}")
            print(f"Exception: {e}")
            return str(e)

    def deletes(self, model, ids: list):
        """删除记录"""
        return self.__Deletes(model, ids)

    def __DeleteByParams(self, model, newParams: dict):
        """根据参数批量删除"""
        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() in ["integerfield", "bigintegerfield"]:
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = int(v)
                except:
                    newParams[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "floatfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = float(v)
                except:
                    newParams[k] = 0.0
        
        try:
            ret = model.objects.filter(**newParams).delete()
            log.info("delete===============>{}".format(ret))
            return None
        except ProtectedError:
            return str(ProtectedError)

    def deletebyparams(self, model, ids: list):
        """根据参数批量删除"""
        return self.__DeleteByParams(model, ids)

    def to_list(self, datas, model=None):
        """将查询结果转换为列表"""
        dataList = []
        try:
            dataList = [model_to_dict(i) for i in datas]
        except Exception as e:
            print(Exception, ":", e)

        if model is None:
            model = self

        column_list = []
        try:
            for col in model._meta.fields:
                if str(col.get_internal_type()).lower() == "datetimefield":
                    column_list.append(col.name)

            for k, v in enumerate(dataList):
                for key, val in v.items():
                    if key in column_list:
                        dataList[k][key] = dataList[k][key].strftime('%Y-%m-%d %H:%M:%S')
        except:
            pass
        return dataList

    def getallcolumn(self, model):
        """获取当前模型的所有字段"""
        column_list = []
        for col in model._meta.fields:
            column_list.append(col.name)
        return column_list
