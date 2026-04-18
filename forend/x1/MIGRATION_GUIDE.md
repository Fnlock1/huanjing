# 前端 Vue2 到 Vue3 迁移说明

## 已完成的工作

### 1. 项目配置 ✅
- ✅ 更新 `package.json` 添加 Vue3 相关依赖
  - Element Plus (替代 Element UI)
  - Vue Router 5
  - Pinia (替代 Vuex)
  - Axios (替代 vue-resource)
  - Swiper, animate.css, vue-quill-editor

- ✅ 更新 `vite.config.js`
  - 配置端口: 8082
  - 配置代理: `/api` → `http://localhost:8000`
  - 配置路径别名: `@` → `src`

### 2. 核心配置文件 ✅
- ✅ `src/config/config.js` - API 基础配置
- ✅ `src/config/menu.js` - 菜单权限配置
- ✅ `src/utils/http.js` - Axios 请求封装
- ✅ `src/utils/system.js` - 工具函数（权限验证、时间获取）
- ✅ `src/common/validate.js` - 表单验证工具

### 3. 路由配置 ✅
- ✅ `src/router/index.js` - Vue Router 4 配置
  - 所有路由已配置
  - 使用懒加载: `() => import()`

### 4. 主入口文件 ✅
- ✅ `src/main.js` - Vue3 应用初始化
  - 注册 Element Plus（中文语言包）
  - 注册所有 Element Plus 图标
  - 配置全局属性

### 5. 应用组件 ✅
- ✅ `src/App.vue` - 根组件（Vue3 语法）
  - 全局样式已迁移
  - Quill 编辑器样式配置

### 6. 环境变量 ✅
- ✅ `.env.development` - 开发环境配置
- ✅ `.env.production` - 生产环境配置

### 7. 资源文件 ✅
- ✅ `src/assets/` - 所有图片、CSS、字体文件
- ✅ `public/` - 公共资源（favicon、swiper、验证码插件）

### 8. 页面组件 ✅
- ✅ 所有页面已从源项目复制
  - pages/login/login.vue (已转换为 Vue3)
  - pages/register/register.vue
  - pages/home/home.vue
  - pages/center/center.vue
  - pages/news/news-list.vue
  - pages/news/news-detail.vue
  - pages/qihoushuju/list.vue
  - pages/qihoushuju/detail.vue
  - pages/qihoushuju/add.vue
  - pages/yonghu/list.vue
  - pages/yonghu/detail.vue
  - pages/yonghu/add.vue
  - pages/newstype/list.vue
  - pages/newstype/detail.vue
  - pages/newstype/add.vue
  - pages/storeup/list.vue
  - pages/index.vue (主布局)
  - pages/pay.vue

### 9. 公共组件 ✅
- ✅ components/Breadcrumb.vue
- ✅ components/FileUpload.vue
- ✅ components/Editor.vue
- ✅ components/CountDown.vue
- ✅ components/img.vue
- ✅ components/timeable.vue

## 开发服务器状态

✅ **开发服务器已启动**
- 地址: http://localhost:8082
- 命令: `npm run dev`

## 重要变更说明

### Vue2 → Vue3 语法变更

#### 1. 登录页面已转换 (login.vue)
- ✅ `data()` → `ref()`
- ✅ `methods` → 普通函数
- ✅ `created/mounted` → `onMounted`
- ✅ `this.$router` → `useRouter()`
- ✅ `this.$message` → `proxy.$message`
- ✅ `@change.native` → `@change`
- ✅ SCSS → 普通 CSS

#### 2. 其他页面待转换
其余页面仍为 Vue2 语法，需要手动转换。转换规则：

```javascript
// Vue2 Options API
export default {
  data() {
    return { count: 0 }
  },
  methods: {
    increment() { this.count++ }
  },
  mounted() { console.log('mounted') }
}

// Vue3 Composition API
<script setup>
import { ref, onMounted } from 'vue'
const count = ref(0)
const increment = () => count.value++
onMounted(() => console.log('mounted'))
</script>
```

### Element UI → Element Plus 变更

1. **图标注册**
   - 旧: `<i class="el-icon-edit"></i>`
   - 新: `<el-icon><Edit /></el-icon>`

2. **@change.native**
   - 旧: `@change.native="handler"`
   - 新: `@change="handler"`

3. **样式穿透**
   - 旧: `/deep/` 或 `::v-deep`
   - 新: `:deep()`

### vue-resource → Axios 变更

```javascript
// Vue2 + vue-resource
this.$http.get('url', {params: {...}}).then(res => {
  if (res.data.code === 0) { }
})

// Vue3 + axios
import http from '@/utils/http'
http.get('url', { params: {...} }).then(res => {
  if (res.code === 0) { }
})
```

## 后续工作

### 必须完成
1. **转换所有页面组件为 Vue3 语法**
   - 除 login.vue 外，其他页面仍为 Vue2 语法
   - 需要逐个文件转换
   - 预计时间: 6-8 小时

2. **转换所有公共组件为 Vue3 语法**
   - Breadcrumb.vue
   - FileUpload.vue
   - Editor.vue
   - CountDown.vue
   - img.vue
   - timeable.vue

3. **测试所有功能**
   - 登录/注册
   - 数据列表
   - 数据添加/编辑
   - 文件上传
   - 富文本编辑器

### 可选优化
1. 移除不需要的依赖
2. 优化样式（统一使用 CSS 变量）
3. 添加 TypeScript 支持
4. 添加单元测试

## 快速开始

```bash
# 进入项目目录
cd f:\接单\毕业设计3份\粮食产量预测\forend\x1

# 安装依赖（已完成）
npm install

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build
```

## 技术栈

- **框架**: Vue 3.5.31
- **构建工具**: Vite 8.0.3
- **UI 库**: Element Plus 2.5.0
- **路由**: Vue Router 5.0.4
- **状态管理**: Pinia 3.0.4
- **HTTP 客户端**: Axios 1.6.0
- **富文本编辑器**: Vue Quill Editor
- **轮播图**: Swiper 5.2.0
- **动画**: Animate.css 4.1.1

## 注意事项

1. **不使用 SASS**
   - 所有样式使用普通 CSS
   - 已避免 node-sass、sass-loader

2. **后端 API 地址**
   - 开发环境: http://localhost:8000/api/
   - 可在 `.env.development` 中修改

3. **端口配置**
   - 前端: 8082
   - 后端: 8000（需要在 backend 项目启动）

4. **代理配置**
   - `/api` 请求会代理到 `http://localhost:8000`
   - 确保后端服务已启动

## 问题排查

### 页面空白
- 检查控制台错误
- 确认后端服务已启动
- 检查 API 地址配置

### 样式异常
- 检查 Element Plus 是否正确引入
- 确认 CSS 路径正确

### 路由不工作
- 检查 router/index.js 配置
- 确认组件路径正确

## 迁移日期
2026-04-18
