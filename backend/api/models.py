# coding:utf-8
"""
数据库模型定义
"""
from django.db import models
from .base_model import BaseModel
from datetime import datetime


class Users(BaseModel):
    """管理员用户表"""
    __tablename__ = 'users'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    username = models.CharField(max_length=100, null=False, unique=True, verbose_name='用户名')
    password = models.CharField(max_length=100, null=False, verbose_name='密码')
    image = models.TextField(null=True, verbose_name='头像')
    role = models.CharField(max_length=100, default='管理员', verbose_name='角色')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='新增时间')
    
    class Meta:
        db_table = 'users'
        verbose_name = verbose_name_plural = '管理员用户'


class yonghu(BaseModel):
    """用户表"""
    __tablename__ = 'yonghu'
    __loginUser__ = 'yonghuzhanghao'
    __loginUserColumn__ = 'yonghuzhanghao'
    __authPeople__ = '是'
    __sfsh__ = '否'
    __authSeparate__ = '否'
    __thumbsUp__ = '否'
    __intelRecom__ = '否'
    __browseClick__ = '否'
    __foreEndListAuth__ = '否'
    __foreEndList__ = '是'
    __isAdmin__ = '否'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    yonghuzhanghao = models.CharField(max_length=255, null=False, unique=True, verbose_name='用户账号')
    xingming = models.CharField(max_length=255, null=False, verbose_name='姓名')
    mima = models.CharField(max_length=255, null=False, verbose_name='密码')
    xingbie = models.CharField(max_length=255, null=True, verbose_name='性别')
    shouji = models.CharField(max_length=255, null=True, verbose_name='手机')
    touxiang = models.TextField(null=True, verbose_name='头像')
    
    class Meta:
        db_table = 'yonghu'
        verbose_name = verbose_name_plural = '用户'


class qihoushuju(BaseModel):
    """气候数据表"""
    __tablename__ = 'qihoushuju'
    __authPeople__ = '否'
    __sfsh__ = '否'
    __authSeparate__ = '否'
    __thumbsUp__ = '否'
    __intelRecom__ = '否'
    __browseClick__ = '否'
    __foreEndListAuth__ = '否'
    __foreEndList__ = '是'
    __isAdmin__ = '否'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    dangdishijian = models.DateTimeField(null=True, verbose_name='当地时间')
    dimianwendu = models.FloatField(null=True, verbose_name='地面温度')
    qixiangzhandaqiya = models.FloatField(null=True, verbose_name='气象站大气压')
    haipingmiandaqiya = models.FloatField(null=True, verbose_name='海平面大气压')
    xiangduishidu = models.FloatField(null=True, verbose_name='相对湿度')
    fengxiang = models.CharField(max_length=255, null=True, verbose_name='风向')
    teshutianqi = models.CharField(max_length=255, null=True, verbose_name='特殊天气')
    pingjunfengsu = models.FloatField(null=True, verbose_name='平均风速')
    zhongyaotianqi = models.CharField(max_length=255, null=True, verbose_name='重要天气')
    zongyunliang = models.CharField(max_length=255, null=True, verbose_name='总云量')
    nengjiandu = models.CharField(max_length=255, null=True, verbose_name='能见度')
    ludianwendu = models.FloatField(null=True, verbose_name='露点温度')
    
    class Meta:
        db_table = 'qihoushuju'
        verbose_name = verbose_name_plural = '气候数据'


class newstype(BaseModel):
    """新闻分类表"""
    __tablename__ = 'newstype'
    __authTables__ = {}
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    typename = models.CharField(max_length=255, null=False, verbose_name='分类名称')
    
    class Meta:
        db_table = 'newstype'
        verbose_name = verbose_name_plural = '公告信息分类'


class news(BaseModel):
    """新闻公告表"""
    __tablename__ = 'news'
    __authTables__ = {}
    __thumbsUp__ = '是'
    __intelRecom__ = '是'
    __browseClick__ = '是'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    title = models.CharField(max_length=255, null=False, verbose_name='标题')
    introduction = models.TextField(null=True, verbose_name='简介')
    typename = models.CharField(max_length=255, null=True, verbose_name='分类名称')
    name = models.CharField(max_length=255, null=True, verbose_name='发布人')
    headportrait = models.TextField(null=True, verbose_name='头像')
    clicknum = models.IntegerField(null=True, default='0', verbose_name='点击次数')
    clicktime = models.DateTimeField(auto_now=True, null=True, verbose_name='最近点击时间')
    thumbsupnum = models.IntegerField(null=True, default='0', verbose_name='赞')
    crazilynum = models.IntegerField(null=True, default='0', verbose_name='踩')
    storeupnum = models.IntegerField(null=True, default='0', verbose_name='收藏数')
    picture = models.TextField(null=False, verbose_name='图片')
    content = models.TextField(null=False, verbose_name='内容')
    
    class Meta:
        db_table = 'news'
        verbose_name = verbose_name_plural = '公告信息'


class storeup(BaseModel):
    """收藏表"""
    __tablename__ = 'storeup'
    __authTables__ = {}
    __authSeparate__ = '是'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    userid = models.BigIntegerField(null=False, verbose_name='用户id')
    refid = models.BigIntegerField(null=True, verbose_name='商品id')
    tablename = models.CharField(max_length=255, null=True, verbose_name='表名')
    name = models.CharField(max_length=255, null=False, verbose_name='名称')
    picture = models.TextField(null=True, verbose_name='图片')
    type = models.CharField(max_length=255, null=True, default='1', verbose_name='类型')
    inteltype = models.CharField(max_length=255, null=True, verbose_name='推荐类型')
    remark = models.CharField(max_length=255, null=True, verbose_name='备注')
    
    class Meta:
        db_table = 'storeup'
        verbose_name = verbose_name_plural = '收藏表'


class Config(BaseModel):
    """配置表"""
    __tablename__ = 'config'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    name = models.CharField(max_length=100, null=False, unique=True, verbose_name='配置参数名称')
    value = models.CharField(max_length=100, null=True, verbose_name='配置参数值')
    url = models.CharField(max_length=500, null=True, verbose_name='url')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        db_table = 'config'
        verbose_name = verbose_name_plural = '配置文件'


class Soil(BaseModel):
    """土壤信息表"""
    __tablename__ = 'soil'
    __authPeople__ = '否'
    __sfsh__ = '否'
    __authSeparate__ = '否'
    __thumbsUp__ = '否'
    __intelRecom__ = '否'
    __browseClick__ = '否'
    __foreEndListAuth__ = '否'
    __foreEndList__ = '是'
    __isAdmin__ = '否'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    # 土壤基本信息
    tudimingcheng = models.CharField(max_length=255, null=True, verbose_name='土壤名称')
    tudirayleixing = models.CharField(max_length=255, null=True, verbose_name='土地类型')
    turangfeili = models.CharField(max_length=255, null=True, verbose_name='土壤肥力')  # 如：高、中、低
    turangzhidi = models.CharField(max_length=255, null=True, verbose_name='土壤质地')  # 如：壤土、砂土、粘土
    turangleixing = models.CharField(max_length=255, null=True, verbose_name='土壤类型')  # 如：黑土、红壤等
    
    # 土壤化学性质
    turangphzhi = models.FloatField(null=True, verbose_name='土壤pH值')
    youjizhihanliang = models.FloatField(null=True, verbose_name='有机质含量')  # g/kg
    danlinjiahanliang = models.CharField(max_length=255, null=True, verbose_name='氮磷钾含量')  # 综合描述
    danhanliang = models.FloatField(null=True, verbose_name='氮含量')  # mg/kg
    linhanliang = models.FloatField(null=True, verbose_name='磷含量')  # mg/kg
    jiahanliang = models.FloatField(null=True, verbose_name='钾含量')  # mg/kg
    yanjiandu = models.FloatField(null=True, verbose_name='盐碱度')
    zhongjinshuhanliang = models.FloatField(null=True, verbose_name='重金属含量')  # mg/kg
    
    # 土壤物理性质
    turangshidu = models.FloatField(null=True, verbose_name='土壤湿度')  # %
    turangwendu = models.FloatField(null=True, verbose_name='土壤温度')  # ℃
    turangshendu = models.FloatField(null=True, verbose_name='土壤深度')  # cm
    paishuixing = models.CharField(max_length=255, null=True, verbose_name='排水性')  # 如：良好、一般、差
    baoshuinengli = models.CharField(max_length=255, null=True, verbose_name='保水能力')  # 如：强、中、弱
    
    # 地理位置
    weizhi = models.CharField(max_length=255, null=True, verbose_name='位置')
    beizhu = models.TextField(null=True, verbose_name='备注')
    
    class Meta:
        db_table = 'soil'
        verbose_name = verbose_name_plural = '土壤信息'


class Seed(BaseModel):
    """种子信息表"""
    __tablename__ = 'seed'
    __authPeople__ = '否'
    __sfsh__ = '否'
    __authSeparate__ = '否'
    __thumbsUp__ = '否'
    __intelRecom__ = '否'
    __browseClick__ = '否'
    __foreEndListAuth__ = '否'
    __foreEndList__ = '是'
    __isAdmin__ = '否'
    
    id = models.BigIntegerField(primary_key=True, auto_created=True, verbose_name='主键')
    addtime = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    # 种子基本信息
    zhongzimingcheng = models.CharField(max_length=255, null=False, verbose_name='种子名称')
    zhongzipinzhong = models.CharField(max_length=255, null=True, verbose_name='种子品种')
    zuowuleixing = models.CharField(max_length=255, null=True, verbose_name='作物类型')  # 如：蔬菜、粮食、水果
    pinpai = models.CharField(max_length=255, null=True, verbose_name='品牌')
    chandi = models.CharField(max_length=255, null=True, verbose_name='产地')
    
    # 生长特性
    fayoutlv = models.FloatField(null=True, verbose_name='发芽率')  # %
    shengzhouqi = models.IntegerField(null=True, verbose_name='生长周期')  # 天数
    shiyiwendufanwei = models.CharField(max_length=255, null=True, verbose_name='适宜温度范围')  # 如：15-25℃
    kangbingxing = models.CharField(max_length=255, null=True, verbose_name='抗病性')  # 如：强、中、弱
    kanghanxing = models.CharField(max_length=255, null=True, verbose_name='抗旱性')  # 如：强、中、弱
    kanghandu = models.FloatField(null=True, verbose_name='抗寒度')  # 等级
    chanliangqianli = models.FloatField(null=True, verbose_name='产量潜力')  # kg/亩
    
    # 成熟与播种
    chengshuqi = models.CharField(max_length=255, null=True, verbose_name='成熟期')  # 如：早熟、中熟、晚熟
    bozhongjijie = models.CharField(max_length=255, null=True, verbose_name='播种季节')  # 如：春、夏、秋
    
    # 种子特征
    zhongzidaxiao = models.CharField(max_length=255, null=True, verbose_name='种子大小')  # 如：大、中、小
    zhongziyanse = models.CharField(max_length=255, null=True, verbose_name='种子颜色')
    zhongzichundu = models.FloatField(null=True, verbose_name='种子纯度')  # %
    
    # 质量与认证
    baozhiqi = models.IntegerField(null=True, verbose_name='保质期')  # 月
    renzhengxinxi = models.CharField(max_length=255, null=True, verbose_name='认证信息')  # 如：有机、无农药
    
    # 图片与描述
    tupian = models.TextField(null=True, verbose_name='图片')
    miaoshu = models.TextField(null=True, verbose_name='描述')
    
    class Meta:
        db_table = 'seed'
        verbose_name = verbose_name_plural = '种子信息'
