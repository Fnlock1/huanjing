<template>
    <div class="admin-list-container">
        <el-card>
            <template #header>
                <div class="card-header">
                    <h3>用户管理</h3>
                    <el-button type="primary" @click="handleAdd">新增用户</el-button>
                </div>
            </template>
            
            <el-form :inline="true" :model="searchForm" class="search-form">
                <el-form-item label="用户账号">
                    <el-input v-model="searchForm.yonghuzhanghao" placeholder="请输入用户账号" clearable />
                </el-form-item>
                <el-form-item label="姓名">
                    <el-input v-model="searchForm.xingming" placeholder="请输入姓名" clearable />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="getDataList">查询</el-button>
                    <el-button @click="resetSearch">重置</el-button>
                </el-form-item>
            </el-form>
            
            <el-table :data="dataList" border style="width: 100%">
                <el-table-column prop="yonghuzhanghao" label="用户账号" width="150" />
                <el-table-column prop="xingming" label="姓名" width="120" />
                <el-table-column prop="xingbie" label="性别" width="80" />
                <el-table-column prop="shouji" label="手机" width="130" />
                <el-table-column prop="touxiang" label="头像" width="100">
                    <template #default="{row}">
                        <el-image v-if="row.touxiang" :src="getImageUrl(row.touxiang)" :preview-src-list="[getImageUrl(row.touxiang)]" style="width: 50px; height: 50px; border-radius: 4px" />
                    </template>
                </el-table-column>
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
        
        <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
            <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
                <el-form-item label="用户账号" prop="yonghuzhanghao">
                    <el-input v-model="form.yonghuzhanghao" :disabled="isEdit" />
                </el-form-item>
                <el-form-item label="姓名" prop="xingming">
                    <el-input v-model="form.xingming" />
                </el-form-item>
                <el-form-item label="密码" prop="mima">
                    <el-input v-model="form.mima" type="password" :placeholder="isEdit ? '不修改请留空' : '请输入密码'" />
                </el-form-item>
                <el-form-item label="性别">
                    <el-select v-model="form.xingbie">
                        <el-option label="男" value="男" />
                        <el-option label="女" value="女" />
                    </el-select>
                </el-form-item>
                <el-form-item label="手机">
                    <el-input v-model="form.shouji" />
                </el-form-item>
                <el-form-item label="头像">
                    <el-upload
                        class="avatar-uploader"
                        action="/api/file/upload"
                        :headers="uploadHeaders"
                        :show-file-list="false"
                        :on-success="handleAvatarSuccess"
                        :on-error="handleAvatarError"
                    >
                        <img v-if="form.touxiang" :src="getImageUrl(form.touxiang)" class="avatar" />
                        <el-icon v-else class="avatar-uploader-icon"><Plus /></el-icon>
                    </el-upload>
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
    name: 'YonghuList',
    data() {
        return {
            dataList: [],
            page: 1,
            limit: 10,
            total: 0,
            searchForm: {
                yonghuzhanghao: '',
                xingming: ''
            },
            dialogVisible: false,
            isEdit: false,
            form: {
                yonghuzhanghao: '',
                xingming: '',
                mima: '',
                xingbie: '',
                shouji: '',
                touxiang: ''
            },
            rules: {
                yonghuzhanghao: [{ required: true, message: '请输入用户账号', trigger: 'blur' }],
                xingming: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
                mima: [{ required: true, message: '请输入密码', trigger: 'blur' }]
            },
            uploadHeaders: {
                'Token': localStorage.getItem('frontToken') || ''
            }
        }
    },
    computed: {
        dialogTitle() {
            return this.isEdit ? '编辑用户' : '新增用户'
        }
    },
    mounted() {
        this.getDataList()
    },
    methods: {
        getImageUrl(path) {
            if (!path) return ''
            if (path.startsWith('http')) return path
            // 拼接完整URL（去掉baseUrl中的/api部分）
            const baseUrl = this.$config.baseUrl.replace(/\/api\/?$/, '')
            return baseUrl + path
        },
        formatDate(date) {
            if (!date) return ''
            const d = new Date(date)
            return d.toLocaleString('zh-CN')
        },
        async getDataList() {
            const params = { 
                page: this.page, 
                limit: this.limit,
                ...this.searchForm
            }
            const res = await http.get('yonghu/page', { params })
            if (res.code === 0) {
                this.dataList = res.data.list
                this.total = res.data.total
            }
        },
        resetSearch() {
            this.searchForm = { yonghuzhanghao: '', xingming: '' }
            this.getDataList()
        },
        handleAdd() {
            this.isEdit = false
            this.form = {
                yonghuzhanghao: '',
                xingming: '',
                mima: '',
                xingbie: '',
                shouji: '',
                touxiang: ''
            }
            this.dialogVisible = true
        },
        handleEdit(row) {
            this.isEdit = true
            this.form = { ...row, mima: '' }
            this.dialogVisible = true
        },
        handleAvatarSuccess(res, file) {
            console.log('上传成功响应:', res)
            if (res.code === 0) {
                // 使用后端返回的URL，拼接完整路径
                const fileUrl = res.data.url
                if (fileUrl.startsWith('http')) {
                    this.form.touxiang = fileUrl
                } else {
                    // 拼接完整URL（去掉baseUrl中的/api部分）
                    const baseUrl = this.$config.imgBase
                    this.form.touxiang = baseUrl + fileUrl
                }
                console.log('头像URL已保存:', this.form.touxiang)
                this.$message.success('上传成功')
            } else {
                this.$message.error(res.msg || '上传失败')
            }
        },
        handleAvatarError(err, file) {
            console.error('上传失败:', err)
            this.$message.error('上传失败，请重试')
        },
        async handleSubmit() {
            this.$refs.formRef.validate(async (valid) => {
                if (!valid) return
                
                const data = { ...this.form }
                if (this.isEdit && !data.mima) {
                    delete data.mima
                }
                
                if (this.isEdit) {
                    await http.post('yonghu/update', data)
                } else {
                    await http.post('yonghu/save', data)
                }
                this.$message.success('操作成功')
                this.dialogVisible = false
                this.getDataList()
            })
        },
        async handleDelete(row) {
            await this.$confirm('确定删除该用户吗？')
            await http.post('yonghu/delete', { ids: [row.id] })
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

.search-form {
    margin-bottom: 20px;
}

.avatar-uploader .avatar {
    width: 100px;
    height: 100px;
    display: block;
}

.avatar-uploader .el-upload {
    border: 1px dashed var(--el-border-color);
    border-radius: 6px;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    transition: var(--el-transition-duration-fast);
}

.avatar-uploader .el-upload:hover {
    border-color: var(--el-color-primary);
}

.el-icon.avatar-uploader-icon {
    font-size: 28px;
    color: #8c939d;
    width: 100px;
    height: 100px;
    text-align: center;
}
</style>
