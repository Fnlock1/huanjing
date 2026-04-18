<template>
    <div class="admin-layout">
        <el-container>
            <el-aside width="220px" class="admin-aside">
                <div class="logo">
                    <h2>粮食产量预测系统</h2>
                </div>
                <el-menu :default-active="$route.path" router class="admin-menu">
                    <el-menu-item index="/admin/home">
                        <el-icon><HomeFilled /></el-icon>
                        <span>系统首页</span>
                    </el-menu-item>
                    
                    <el-sub-menu index="user">
                        <template #title>
                            <el-icon><User /></el-icon>
                            <span>用户管理</span>
                        </template>
                        <el-menu-item index="/admin/adminList">管理员管理</el-menu-item>
                        <el-menu-item index="/admin/yonghuList">用户管理</el-menu-item>
                    </el-sub-menu>
                    
                    <el-sub-menu index="data">
                        <template #title>
                            <el-icon><DataAnalysis /></el-icon>
                            <span>数据管理</span>
                        </template>
                        <el-menu-item index="/admin/qihoushujuList">气候数据</el-menu-item>
                        <el-menu-item index="/admin/soilList">土壤信息</el-menu-item>
                        <el-menu-item index="/admin/seedList">种子信息</el-menu-item>
                    </el-sub-menu>
                    
                    <el-sub-menu index="content">
                        <template #title>
                            <el-icon><Document /></el-icon>
                            <span>内容管理</span>
                        </template>
                        <el-menu-item index="/admin/newsList">公告管理</el-menu-item>
                        <el-menu-item index="/admin/newstypeList">分类管理</el-menu-item>
                    </el-sub-menu>
                    
                    <el-menu-item index="/index/home">
                        <el-icon><Back /></el-icon>
                        <span>返回前台</span>
                    </el-menu-item>
                </el-menu>
            </el-aside>
            
            <el-container>
                <el-header class="admin-header">
                    <div class="header-left">
                        <el-breadcrumb separator="/">
                            <el-breadcrumb-item :to="{ path: '/admin/home' }">首页</el-breadcrumb-item>
                            <el-breadcrumb-item>{{ currentTitle }}</el-breadcrumb-item>
                        </el-breadcrumb>
                    </div>
                    <div class="header-right">
                        <span class="username">{{ username }}</span>
                        <el-button type="danger" @click="logout" size="small">退出登录</el-button>
                    </div>
                </el-header>
                
                <el-main class="admin-main">
                    <router-view />
                </el-main>
            </el-container>
        </el-container>
    </div>
</template>

<script>
import { defineComponent } from 'vue'

export default defineComponent({
    name: 'AdminLayout',
    data() {
        return {
            username: localStorage.getItem('adminName') || '管理员'
        }
    },
    computed: {
        currentTitle() {
            const titleMap = {
                '/admin/home': '系统首页',
                '/admin/adminList': '管理员管理',
                '/admin/yonghuList': '用户管理',
                '/admin/qihoushujuList': '气候数据管理',
                '/admin/soilList': '土壤信息管理',
                '/admin/seedList': '种子信息管理',
                '/admin/newsList': '公告管理',
                '/admin/newstypeList': '分类管理'
            }
            return titleMap[this.$route.path] || '管理'
        }
    },
    methods: {
        logout() {
            localStorage.removeItem('Token')
            localStorage.removeItem('adminName')
            localStorage.removeItem('role')
            this.$message.success('退出成功')
            this.$router.push('/login')
        }
    }
})
</script>

<style scoped>
.admin-layout {
    width: 100%;
    height: 100vh;
}

.admin-aside {
    background: #001529;
    overflow-y: auto;
}

.logo {
    height: 60px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #002140;
    padding: 0 20px;
}

.logo h2 {
    color: #fff;
    font-size: 16px;
    margin: 0;
    white-space: nowrap;
}

.admin-menu {
    border-right: none;
    background: #001529;
}

.admin-menu :deep(.el-menu-item),
.admin-menu :deep(.el-sub-menu__title) {
    color: rgba(255, 255, 255, 0.65);
    height: 50px;
    line-height: 50px;
}

.admin-menu :deep(.el-menu-item:hover),
.admin-menu :deep(.el-sub-menu__title:hover) {
    color: #fff;
    background: #1890ff;
}

.admin-menu :deep(.el-menu-item.is-active) {
    color: #fff;
    background: #1890ff;
}

.admin-menu :deep(.el-sub-menu .el-menu-item) {
    height: 45px;
    line-height: 45px;
    background: #000c17 !important;
}

.admin-menu :deep(.el-sub-menu .el-menu-item:hover) {
    background: #1890ff !important;
}

.admin-header {
    background: #fff;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 20px;
    box-shadow: 0 1px 4px rgba(0,21,41,.08);
}

.header-right {
    display: flex;
    align-items: center;
    gap: 15px;
}

.username {
    color: #333;
    font-size: 14px;
}

.admin-main {
    background: #f0f2f5;
    padding: 20px;
    min-height: calc(100vh - 60px);
}
</style>
