<template>
    <div class="admin-list-container">
        <el-card>
            <div class="table-header">
                <h3>土壤信息管理</h3>
                <div class="header-actions">
                    <el-button type="success" @click="handleExport" :disabled="selectedRows.length === 0">
                        导出选中({{ selectedRows.length }})
                    </el-button>
                    <el-button type="primary" @click="handleAdd">新增土壤</el-button>
                </div>
            </div>
            
            <el-form :inline="true" :model="searchForm" class="search-form">
                <el-form-item label="土壤名称">
                    <el-input v-model="searchForm.tudimingcheng" placeholder="请输入土壤名称" clearable />
                </el-form-item>
                <el-form-item label="土地类型">
                    <el-input v-model="searchForm.tudirayleixing" placeholder="请输入土地类型" clearable />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="getDataList">查询</el-button>
                    <el-button @click="resetSearch">重置</el-button>
                </el-form-item>
            </el-form>
            
            <el-table :data="dataList" border style="width: 100%" @selection-change="handleSelectionChange" ref="tableRef">
                <el-table-column type="selection" width="55" />
                <el-table-column prop="tudimingcheng" label="土壤名称" width="150" />
                <el-table-column prop="tudirayleixing" label="土地类型" width="120" />
                <el-table-column prop="turangfeili" label="土壤肥力" width="100" />
                <el-table-column prop="turangleixing" label="土壤类型" width="120" />
                <el-table-column prop="turangphzhi" label="pH值" width="80" />
                <el-table-column prop="weizhi" label="位置" width="150" />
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
        
        <el-dialog v-model="dialogVisible" :title="dialogTitle" width="800px">
            <el-form :model="form" ref="formRef" label-width="120px">
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="土壤名称" prop="tudimingcheng">
                            <el-input v-model="form.tudimingcheng" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="土地类型">
                            <el-input v-model="form.tudirayleixing" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="土壤肥力">
                            <el-select v-model="form.turangfeili" style="width: 100%">
                                <el-option label="高" value="高" />
                                <el-option label="中" value="中" />
                                <el-option label="低" value="低" />
                            </el-select>
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="土壤质地">
                            <el-input v-model="form.turangzhidi" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="土壤类型">
                            <el-input v-model="form.turangleixing" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="土壤pH值">
                            <el-input-number v-model="form.turangphzhi" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="8">
                        <el-form-item label="氮含量">
                            <el-input-number v-model="form.danhanliang" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="8">
                        <el-form-item label="磷含量">
                            <el-input-number v-model="form.linhanliang" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="8">
                        <el-form-item label="钾含量">
                            <el-input-number v-model="form.jiahanliang" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="土壤湿度">
                            <el-input-number v-model="form.turangshidu" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="土壤温度">
                            <el-input-number v-model="form.turangwendu" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-form-item label="位置">
                    <el-input v-model="form.weizhi" />
                </el-form-item>
                
                <el-form-item label="备注">
                    <el-input v-model="form.beizhu" type="textarea" :rows="3" />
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
    name: 'SoilList',
    data() {
        return {
            dataList: [],
            page: 1,
            limit: 10,
            total: 0,
            searchForm: {
                tudimingcheng: '',
                tudirayleixing: ''
            },
            selectedRows: [],
            dialogVisible: false,
            isEdit: false,
            form: {
                tudimingcheng: '',
                tudirayleixing: '',
                turangfeili: '',
                turangzhidi: '',
                turangleixing: '',
                turangphzhi: null,
                danhanliang: null,
                linhanliang: null,
                jiahanliang: null,
                turangshidu: null,
                turangwendu: null,
                weizhi: '',
                beizhu: ''
            }
        }
    },
    computed: {
        dialogTitle() {
            return this.isEdit ? '编辑土壤信息' : '新增土壤信息'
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
            const res = await http.get('soil/page', { params })
            if (res.code === 0) {
                this.dataList = res.data.list
                this.total = res.data.total
            }
        },
        resetSearch() {
            this.searchForm = { tudimingcheng: '', tudirayleixing: '' }
            this.getDataList()
        },
        handleAdd() {
            this.isEdit = false
            this.form = {
                tudimingcheng: '',
                tudirayleixing: '',
                turangfeili: '',
                turangzhidi: '',
                turangleixing: '',
                turangphzhi: null,
                danhanliang: null,
                linhanliang: null,
                jiahanliang: null,
                turangshidu: null,
                turangwendu: null,
                weizhi: '',
                beizhu: ''
            }
            this.dialogVisible = true
        },
        handleEdit(row) {
            this.isEdit = true
            this.form = { ...row }
            this.dialogVisible = true
        },
        async handleSubmit() {
            if (!this.form.tudimingcheng) {
                this.$message.warning('请输入土壤名称')
                return
            }
            
            if (this.isEdit) {
                await http.post('soil/update', this.form)
            } else {
                await http.post('soil/save', this.form)
            }
            this.$message.success('操作成功')
            this.dialogVisible = false
            this.getDataList()
        },
        async handleDelete(row) {
            await this.$confirm('确定删除该土壤信息吗？')
            await http.post('soil/delete', { ids: [row.id] })
            this.$message.success('删除成功')
            this.getDataList()
        },
        handleSelectionChange(selection) {
            this.selectedRows = selection
        },
        async handleExport() {
            if (this.selectedRows.length === 0) {
                this.$message.warning('请先选择要导出的数据')
                return
            }
            
            try {
                const XLSX = await import('xlsx')
                const exportData = this.selectedRows.map(row => ({
                    '土壤名称': row.tudimingcheng,
                    '土地类型': row.tudirayleixing,
                    '土壤肥力': row.turangfeili,
                    '土壤质地': row.turangzhidi,
                    '土壤类型': row.turangleixing,
                    '土壤pH值': row.turangphzhi,
                    '有机质含量': row.youjizhihanliang,
                    '氮含量(mg/kg)': row.danhanliang,
                    '磷含量(mg/kg)': row.linhanliang,
                    '钾含量(mg/kg)': row.jiahanliang,
                    '土壤湿度(%)': row.turangshidu,
                    '土壤温度(℃)': row.turangwendu,
                    '位置': row.weizhi,
                    '备注': row.beizhu
                }))
                
                const ws = XLSX.utils.json_to_sheet(exportData)
                const wb = XLSX.utils.book_new()
                XLSX.utils.book_append_sheet(wb, ws, '土壤信息')
                
                const fileName = `土壤信息_${new Date().getTime()}.xlsx`
                XLSX.writeFile(wb, fileName)
                
                this.$message.success(`成功导出 ${this.selectedRows.length} 条数据`)
            } catch (error) {
                console.error('导出失败:', error)
                this.$message.error('导出失败，请先安装 xlsx 依赖: npm install xlsx')
            }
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
</style>
