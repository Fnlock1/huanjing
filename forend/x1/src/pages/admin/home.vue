<template>
    <div class="admin-home">
        <el-row :gutter="20">
            <el-col :span="6">
                <el-card class="stat-card">
                    <div class="stat-content">
                        <div class="stat-icon" style="background: #409EFF">
                            <el-icon :size="30"><User /></el-icon>
                        </div>
                        <div class="stat-info">
                            <div class="stat-number">{{ userCount }}</div>
                            <div class="stat-label">用户总数</div>
                        </div>
                    </div>
                </el-card>
            </el-col>
            
            <el-col :span="6">
                <el-card class="stat-card">
                    <div class="stat-content">
                        <div class="stat-icon" style="background: #67C23A">
                            <el-icon :size="30"><DataLine /></el-icon>
                        </div>
                        <div class="stat-info">
                            <div class="stat-number">{{ climateCount }}</div>
                            <div class="stat-label">气候数据</div>
                        </div>
                    </div>
                </el-card>
            </el-col>
            
            <el-col :span="6">
                <el-card class="stat-card">
                    <div class="stat-content">
                        <div class="stat-icon" style="background: #E6A23C">
                            <el-icon :size="30"><SGrid /></el-icon>
                        </div>
                        <div class="stat-info">
                            <div class="stat-number">{{ soilCount }}</div>
                            <div class="stat-label">土壤数据</div>
                        </div>
                    </div>
                </el-card>
            </el-col>
            
            <el-col :span="6">
                <el-card class="stat-card">
                    <div class="stat-content">
                        <div class="stat-icon" style="background: #F56C6C">
                            <el-icon :size="30"><Food /></el-icon>
                        </div>
                        <div class="stat-info">
                            <div class="stat-number">{{ seedCount }}</div>
                            <div class="stat-label">种子数据</div>
                        </div>
                    </div>
                </el-card>
            </el-col>
        </el-row>
        
        <el-row :gutter="20" style="margin-top: 20px">
            <el-col :span="12">
                <el-card>
                    <template #header>
                        <h4>快捷操作</h4>
                    </template>
                    <div class="quick-actions">
                        <el-button @click="$router.push('/admin/yonghuList')">用户管理</el-button>
                        <el-button @click="$router.push('/admin/qihoushujuList')">气候数据</el-button>
                        <el-button @click="$router.push('/admin/soilList')">土壤信息</el-button>
                        <el-button @click="$router.push('/admin/seedList')">种子信息</el-button>
                        <el-button @click="$router.push('/admin/newsList')">公告管理</el-button>
                        <el-button @click="$router.push('/dashboard')">数据大屏</el-button>
                    </div>
                </el-card>
            </el-col>
            
            <el-col :span="12">
                <el-card>
                    <template #header>
                        <h4>系统信息</h4>
                    </template>
                    <div class="system-info">
                        <p><strong>系统名称：</strong>粮食产量预测系统</p>
                        <p><strong>技术栈：</strong>Vue 3 + Django + MySQL</p>
                        <p><strong>当前版本：</strong>V1.0.0</p>
                        <p><strong>更新时间：</strong>{{ currentDate }}</p>
                    </div>
                </el-card>
            </el-col>
        </el-row>
    </div>
</template>

<script>
import { defineComponent } from 'vue'
import http from '@/utils/http.js'

export default defineComponent({
    name: 'AdminHome',
    data() {
        return {
            userCount: 0,
            climateCount: 0,
            soilCount: 0,
            seedCount: 0,
            currentDate: new Date().toLocaleDateString('zh-CN')
        }
    },
    mounted() {
        this.loadStats()
    },
    methods: {
        async loadStats() {
            const [userRes, climateRes, soilRes, seedRes] = await Promise.all([
                http.get('yonghu/page', { params: { page: 1, limit: 1 } }),
                http.get('qihoushuju/page', { params: { page: 1, limit: 1 } }),
                http.get('soil/page', { params: { page: 1, limit: 1 } }),
                http.get('seed/page', { params: { page: 1, limit: 1 } })
            ])
            
            if (userRes.code === 0) this.userCount = userRes.data.total
            if (climateRes.code === 0) this.climateCount = climateRes.data.total
            if (soilRes.code === 0) this.soilCount = soilRes.data.total
            if (seedRes.code === 0) this.seedCount = seedRes.data.total
        }
    }
})
</script>

<style scoped>
.admin-home {
    padding: 20px;
}

.stat-card {
    cursor: pointer;
    transition: all 0.3s;
}

.stat-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.stat-content {
    display: flex;
    align-items: center;
    gap: 20px;
}

.stat-icon {
    width: 60px;
    height: 60px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
}

.stat-info {
    flex: 1;
}

.stat-number {
    font-size: 28px;
    font-weight: bold;
    color: #333;
}

.stat-label {
    font-size: 14px;
    color: #999;
    margin-top: 5px;
}

h4 {
    margin: 0;
    font-size: 16px;
}

.quick-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}

.quick-actions .el-button {
    flex: 1;
    min-width: 120px;
}

.system-info p {
    margin: 12px 0;
    font-size: 14px;
    color: #666;
}

.system-info strong {
    color: #333;
}
</style>
