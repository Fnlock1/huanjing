# 后端数据库模型新增说明

## ✅ 已完成的工作

### 1. 新增数据模型

已在 `backend/api/models.py` 中新增以下两个数据表：

#### 1.1 土壤信息表 (Soil)

**表名**: `soil`

**字段列表**:

| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | BigIntegerField | 主键 |
| addtime | DateTimeField | 创建时间 |
| tudimingcheng | CharField | 土壤名称 |
| tudirayleixing | CharField | 土地类型 |
| turangfeili | CharField | 土壤肥力（高/中/低） |
| turangzhidi | CharField | 土壤质地（壤土/砂土/粘土） |
| turangleixing | CharField | 土壤类型（黑土/红壤等） |
| turangphzhi | FloatField | 土壤pH值 |
| youjizhihanliang | FloatField | 有机质含量（g/kg） |
| danlinjiahanliang | CharField | 氮磷钾含量（综合描述） |
| danhanliang | FloatField | 氮含量（mg/kg） |
| linhanliang | FloatField | 磷含量（mg/kg） |
| jiahanliang | FloatField | 钾含量（mg/kg） |
| yanjiandu | FloatField | 盐碱度 |
| zhongjinshuhanliang | FloatField | 重金属含量（mg/kg） |
| turangshidu | FloatField | 土壤湿度（%） |
| turangwendu | FloatField | 土壤温度（℃） |
| turangshendu | FloatField | 土壤深度（cm） |
| paishuixing | CharField | 排水性（良好/一般/差） |
| baoshuinengli | CharField | 保水能力（强/中/弱） |
| weizhi | CharField | 位置 |
| beizhu | TextField | 备注 |

#### 1.2 种子信息表 (Seed)

**表名**: `seed`

**字段列表**:

| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | BigIntegerField | 主键 |
| addtime | DateTimeField | 创建时间 |
| zhongzimingcheng | CharField | 种子名称（必填） |
| zhongzipinzhong | CharField | 种子品种 |
| zuowuleixing | CharField | 作物类型（蔬菜/粮食/水果） |
| pinpai | CharField | 品牌 |
| chandi | CharField | 产地 |
| fayoutlv | FloatField | 发芽率（%） |
| shengzhouqi | IntegerField | 生长周期（天） |
| shiyiwendufanwei | CharField | 适宜温度范围 |
| kangbingxing | CharField | 抗病性（强/中/弱） |
| kanghanxing | CharField | 抗旱性（强/中/弱） |
| kanghandu | FloatField | 抗寒度（等级） |
| chanliangqianli | FloatField | 产量潜力（kg/亩） |
| chengshuqi | CharField | 成熟期（早熟/中熟/晚熟） |
| bozhongjijie | CharField | 播种季节（春/夏/秋） |
| zhongzidaxiao | CharField | 种子大小（大/中/小） |
| zhongziyanse | CharField | 种子颜色 |
| zhongzichundu | FloatField | 种子纯度（%） |
| baozhiqi | IntegerField | 保质期（月） |
| renzhengxinxi | CharField | 认证信息（有机/无农药） |
| tupian | TextField | 图片 |
| miaoshu | TextField | 描述 |

### 2. 模型特性

两个表都继承了 `BaseModel`，自动具备以下功能：
- ✅ CRUD 操作（增删改查）
- ✅ 分页查询
- ✅ 模糊搜索
- ✅ 条件过滤
- ✅ 排序功能
- ✅ 时间字段自动格式化

## ⚠️ 待完成的工作

### 1. 数据库迁移

**问题**: Python 3.13 与 Django 6.0 存在兼容性问题

**解决方案（选择其一）**:

#### 方案 A: 降级到 Python 3.12（推荐）
```bash
# 安装 Python 3.12
# 创建虚拟环境
python3.12 -m venv venv
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 执行迁移
python manage.py makemigrations
python manage.py migrate
```

#### 方案 B: 等待 Django 6.0 正式发布
Django 6.0 预计 2025 年 4 月正式发布，届时会修复 Python 3.13 的兼容性问题。

### 2. 创建 API 视图

需要在 `backend/api/views.py` 中添加土壤和种子的 API 视图：

```python
from .models import Soil, Seed
from .crud_views import CRUDView

class SoilView(CRUDView):
    model = Soil
    
class SeedView(CRUDView):
    model = Seed
```

### 3. 配置路由

在 `backend/api/urls.py` 中添加路由：

```python
from django.urls import path
from . import views

urlpatterns = [
    # ... 现有路由
    path('soil/list', views.SoilView.as_view({'get': 'list', 'post': 'create'})),
    path('soil/detail/<int:id>', views.SoilView.as_view({'get': 'retrieve'})),
    path('soil/update', views.SoilView.as_view({'post': 'update'})),
    path('soil/delete', views.SoilView.as_view({'post': 'delete'})),
    
    path('seed/list', views.SeedView.as_view({'get': 'list', 'post': 'create'})),
    path('seed/detail/<int:id>', views.SeedView.as_view({'get': 'retrieve'})),
    path('seed/update', views.SeedView.as_view({'post': 'update'})),
    path('seed/delete', views.SeedView.as_view({'post': 'delete'})),
]
```

### 4. 注册到 Admin（可选）

在 `backend/api/admin.py` 中注册：

```python
from django.contrib import admin
from .models import Soil, Seed

@admin.register(Soil)
class SoilAdmin(admin.ModelAdmin):
    list_display = ('id', 'tudimingcheng', 'turangleixing', 'turangphzhi', 'addtime')
    list_filter = ('turangleixing', 'turangfeili')
    search_fields = ('tudimingcheng', 'weizhi')

@admin.register(Seed)
class SeedAdmin(admin.ModelAdmin):
    list_display = ('id', 'zhongzimingcheng', 'zuowuleixing', 'fayoutlv', 'addtime')
    list_filter = ('zuowuleixing', 'pinpai')
    search_fields = ('zhongzimingcheng', 'zhongzipinzhong')
```

## 📝 注意事项

1. **字段命名**: 所有字段使用拼音命名，保持与现有模型一致
2. **必填字段**: 种子名称（zhongzimingcheng）设为必填
3. **数值字段**: 允许为 null，方便部分数据录入
4. **扩展性**: 可根据实际需求添加更多字段

## 🔧 测试建议

数据库迁移成功后，建议测试以下功能：

1. **土壤信息**:
   - 添加不同地区的土壤数据
   - 测试 pH 值、营养成分等数值范围
   - 验证位置和备注字段

2. **种子信息**:
   - 添加不同作物类型的种子
   - 测试发芽率、生长周期等数值
   - 验证图片上传功能
   - 测试认证信息字段

## 📚 相关文档

- Django 模型文档: https://docs.djangoproject.com/en/dev/topics/db/models/
- Django REST Framework: https://www.django-rest-framework.org/
- 项目 README: backend/README.md

---

**创建时间**: 2026-04-18
**最后更新**: 2026-04-18
