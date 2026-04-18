from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from api import models
from util.codes import *
import util.message as mes
from api.base_model import BaseModel
import os
import time
from django.conf import settings

# Create your views here.


class SoilView(BaseModel):
    """土壤信息视图"""
    __model__ = models.Soil
    __tablename__ = 'soil'


class SeedView(BaseModel):
    """种子信息视图"""
    __model__ = models.Seed
    __tablename__ = 'seed'


def soil_list(request):
    """获取土壤列表"""
    if request.method == 'GET':
        return SoilView().page(models.Soil, models.Soil, request)


def soil_detail(request, soil_id):
    """获取土壤详情"""
    if request.method == 'GET':
        request.session['req_dict'] = {'id': soil_id}
        return SoilView().getbyid(models.Soil, models.Soil, request)


def soil_create(request):
    """创建土壤记录"""
    if request.method in ['POST', 'GET']:
        return SoilView().createbyreq(models.Soil, models.Soil, request)


def soil_update(request, soil_id):
    """更新土壤记录"""
    if request.method in ['POST', 'PUT']:
        req_dict = request.session.get('req_dict', {})
        req_dict['id'] = soil_id
        request.session['req_dict'] = req_dict
        return SoilView().updatebyparams(models.Soil, models.Soil, request)


def soil_delete(request, soil_id):
    """删除土壤记录"""
    if request.method in ['POST', 'DELETE']:
        # 确保ids是列表格式
        request.session['req_dict'] = {'ids': [int(soil_id)]}
        return SoilView().deletes(models.Soil, models.Soil, request)


def seed_list(request):
    """获取种子列表"""
    if request.method == 'GET':
        return SeedView().page(models.Seed, models.Seed, request)


def seed_detail(request, seed_id):
    """获取种子详情"""
    if request.method == 'GET':
        request.session['req_dict'] = {'id': seed_id}
        return SeedView().getbyid(models.Seed, models.Seed, request)


def seed_create(request):
    """创建种子记录"""
    if request.method in ['POST', 'GET']:
        return SeedView().createbyreq(models.Seed, models.Seed, request)


def seed_update(request, seed_id):
    """更新种子记录"""
    if request.method in ['POST', 'PUT']:
        req_dict = request.session.get('req_dict', {})
        req_dict['id'] = seed_id
        request.session['req_dict'] = req_dict
        return SeedView().updatebyparams(models.Seed, models.Seed, request)


def seed_delete(request, seed_id):
    """删除种子记录"""
    if request.method in ['POST', 'DELETE']:
        # 确保ids是列表格式
        request.session['req_dict'] = {'ids': [int(seed_id)]}
        return SeedView().deletes(models.Seed, models.Seed, request)


@csrf_exempt
def file_upload(request):
    """
    文件上传接口
    """
    if request.method == 'POST':
        # 清除session中的req_dict，避免文件对象被序列化
        if 'req_dict' in request.session:
            del request.session['req_dict']
        
        if 'file' not in request.FILES:
            return JsonResponse({'code': 1, 'msg': '请选择文件'})
        
        file = request.FILES['file']
        
        # 验证文件类型
        allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'image/jpg', 'video/mp4']
        if file.content_type not in allowed_types:
            return JsonResponse({'code': 1, 'msg': '不支持的文件类型'})
        
        # 验证文件大小 (10MB for images, 50MB for videos)
        max_size = 50 * 1024 * 1024 if 'video' in file.content_type else 10 * 1024 * 1024
        if file.size > max_size:
            size_mb = max_size / (1024 * 1024)
            return JsonResponse({'code': 1, 'msg': f'文件大小不能超过{size_mb}MB'})
        
        # 创建上传目录
        upload_dir = os.path.join(settings.MEDIA_ROOT, 'uploads')
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir)
        
        # 生成文件名
        timestamp = int(time.time())
        file_ext = os.path.splitext(file.name)[1]
        new_filename = f"{timestamp}_{file.name}"
        file_path = os.path.join(upload_dir, new_filename)
        
        # 保存文件
        with open(file_path, 'wb+') as destination:
            for chunk in file.chunks():
                destination.write(chunk)
        
        # 返回文件URL
        file_url = f"/media/uploads/{new_filename}"
        
        return JsonResponse({
            'code': 0,
            'msg': '上传成功',
            'data': {
                'url': file_url,
                'name': new_filename
            }
        })
    
    return JsonResponse({'code': 1, 'msg': '请求方法错误'})
