<template>
    <div class="admin-list-container">
        <el-card>
            <template #header>
                <div class="card-header">
                    <h3>管理员管理</h3>
                    <el-button type="primary" @click="handleAdd">新增管理员</el-button>
                </div>
            </template>
            
            <el-table :data="dataList" border style="width: 100%">
                <el-table-column prop="username" label="用户名" width="150" />
                <el-table-column prop="role" label="角色" width="120" />
                <el-table-column prop="addtime" label="创建时间" width="180">
                    <template #default="{row}">
                        {{ formatDate(row.addtime) }}
                    </template>
                </el-table-column>
                <el-table-column label="操作" fixed="right" width="150">
                    <template #default="{row}">
                        <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
                        <el-button type="danger" link @click="handleDelete(row)">删除</el-button>
                    </template>
                </el-table-column>
            </el-table>
            
            <el-pagination
                v-model:current-page="page"
                :page-size="limit"
                :total="total"
                layout="total, prev, pager, next"
                @current-change="getDataList"
                style="margin-top: 20px; justify-content: flex-end"
            />
        </el-card>
        
        <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
            <el-form :model="form" label-width="80px">
                <el-form-item label="用户名">
                    <el-input v-model="form.username" :disabled="isEdit" />
                </el-form-item>
                <el-form-item label="密码">
                    <el-input v-model="form.password" type="password" :placeholder="isEdit ? '不修改请留空' : '请输入密码'" />
                </el-form-item>
                <el-form-item label="角色">
                    <el-input v-model="form.role" />
                </el-form-item>
            </el-form>
            <template #footer>
                <el-button @click="dialogVisible = false">取消</el-button>
                <el-button type="primary" @click="handleSubmit">确定</el-button>
            </template>
        </el-dialog>
    </div>
</template>

<script>
import { defineComponent } from 'vue'
import http from '@/utils/http.js'

export default defineComponent({
    name: 'AdminList',
    data() {
        return {
            dataList: [],
            page: 1,
            limit: 10,
            total: 0,
            dialogVisible: false,
            isEdit: false,
            form: {
                username: '',
                password: '',
                role: ''
            }
        }
    },
    computed: {
        dialogTitle() {
            return this.isEdit ? '编辑管理员' : '新增管理员'
        }
    },
    mounted() {
        this.getDataList()
    },
    methods: {
        formatDate(date) {
            if (!date) return ''
            const d = new Date(date)
            return d.toLocaleString('zh-CN')
        },
        async getDataList() {
            const params = { page: this.page, limit: this.limit }
            const res = await http.get('users/page', { params })
            if (res.code === 0) {
                this.dataList = res.data.list
                this.total = res.data.total
            }
        },
        handleAdd() {
            this.isEdit = false
            this.form = { username: '', password: '', role: '管理员' }
            this.dialogVisible = true
        },
        handleEdit(row) {
            this.isEdit = true
            this.form = { ...row, password: '' }
            this.dialogVisible = true
        },
        async handleSubmit() {
            if (!this.form.username || (!this.isEdit && !this.form.password)) {
                this.$message.warning('请填写完整信息')
                return
            }
            
            const data = { ...this.form }
            if (this.isEdit && !data.password) {
                delete data.password
            }
            
            if (this.isEdit) {
                await http.post(`users/update`, data)
            } else {
                await http.post(`users/save`, data)
            }
            this.$message.success('操作成功')
            this.dialogVisible = false
            this.getDataList()
        },
        async handleDelete(row) {
            await this.$confirm('确定删除该管理员吗？')
            await http.post(`users/delete`, { ids: [row.id] })
            this.$message.success('删除成功')
            this.getDataList()
        }
    }
})
</script>

<style scoped>
.admin-list-container {
    padding: 20px;
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.card-header h3 {
    margin: 0;
    font-size: 18px;
}
</style>
