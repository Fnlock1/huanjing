<template>
    <div class="admin-list-container">
        <el-card>
            <div class="table-header">
                <h3>分类管理</h3>
                <div class="header-actions">
                    <el-button type="success" @click="handleExport" :disabled="selectedRows.length === 0">
                        导出选中({{ selectedRows.length }})
                    </el-button>
                    <el-button type="primary" @click="handleAdd">新增分类</el-button>
                </div>
            </div>
            
            <el-form :inline="true" :model="searchForm" class="search-form">
                <el-form-item label="分类名称">
                    <el-input v-model="searchForm.typename" placeholder="请输入分类名称" clearable />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="getDataList">查询</el-button>
                    <el-button @click="resetSearch">重置</el-button>
                </el-form-item>
            </el-form>
            
            <el-table :data="dataList" border style="width: 100%" @selection-change="handleSelectionChange">
                <el-table-column type="selection" width="55" />
                <el-table-column type="index" label="序号" width="80" />
                <el-table-column prop="typename" label="分类名称" width="300" />
                <el-table-column prop="addtime" label="创建时间" width="200">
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
            <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
                <el-form-item label="分类名称" prop="typename">
                    <el-input v-model="form.typename" placeholder="请输入分类名称" />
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
    name: 'NewstypeList',
    data() {
        return {
            dataList: [],
            page: 1,
            limit: 10,
            total: 0,
            selectedRows: [],
            searchForm: {
                typename: ''
            },
            dialogVisible: false,
            isEdit: false,
            form: {
                typename: ''
            },
            rules: {
                typename: [{ required: true, message: '请输入分类名称', trigger: 'blur' }]
            }
        }
    },
    computed: {
        dialogTitle() {
            return this.isEdit ? '编辑分类' : '新增分类'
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
            const params = { 
                page: this.page, 
                limit: this.limit,
                ...this.searchForm
            }
            const res = await http.get('newstype/page', { params })
            if (res.code === 0) {
                this.dataList = res.data.list
                this.total = res.data.total
            }
        },
        resetSearch() {
            this.searchForm = { typename: '' }
            this.getDataList()
        },
        handleSelectionChange(selection) {
            this.selectedRows = selection
        },
        handleAdd() {
            this.isEdit = false
            this.form = { typename: '' }
            this.dialogVisible = true
        },
        handleEdit(row) {
            this.isEdit = true
            this.form = { ...row }
            this.dialogVisible = true
        },
        async handleSubmit() {
            this.$refs.formRef.validate(async (valid) => {
                if (!valid) return
                
                if (this.isEdit) {
                    await http.post('newstype/update', this.form)
                } else {
                    await http.post('newstype/save', this.form)
                }
                this.$message.success('操作成功')
                this.dialogVisible = false
                this.getDataList()
            })
        },
        async handleDelete(row) {
            await this.$confirm('确定删除该分类吗？删除后该分类下的公告将失去分类关联')
            await http.post('newstype/delete', { ids: [row.id] })
            this.$message.success('删除成功')
            this.getDataList()
        },
        async handleExport() {
            if (this.selectedRows.length === 0) {
                this.$message.warning('请先选择要导出的数据')
                return
            }
            
            try {
                const XLSX = await import('xlsx')
                const exportData = this.selectedRows.map(row => ({
                    '分类名称': row.typename,
                    '创建时间': this.formatDate(row.addtime)
                }))
                
                const ws = XLSX.utils.json_to_sheet(exportData)
                const wb = XLSX.utils.book_new()
                XLSX.utils.book_append_sheet(wb, ws, '分类管理')
                
                const fileName = `分类管理_${new Date().getTime()}.xlsx`
                XLSX.writeFile(wb, fileName)
                
                this.$message.success(`成功导出 ${this.selectedRows.length} 条数据`)
            } catch (error) {
                console.error('导出失败:', error)
                this.$message.error('导出失败')
            }
        }
    }
})
</script>

<style scoped>
.admin-list-container {
    padding: 20px;
}

.table-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.table-header h3 {
    margin: 0;
    font-size: 18px;
}

.header-actions {
    display: flex;
    gap: 10px;
}

.search-form {
    margin-bottom: 20px;
}
</style>
