<template>
    <div class="admin-list-container">
        <el-card>
            <div class="table-header">
                <h3>种子信息管理</h3>
                <div class="header-actions">
                    <el-button type="success" @click="handleExport" :disabled="selectedRows.length === 0">
                        导出选中({{ selectedRows.length }})
                    </el-button>
                    <el-button type="primary" @click="handleAdd">新增种子</el-button>
                </div>
            </div>
            
            <el-form :inline="true" :model="searchForm" class="search-form">
                <el-form-item label="种子名称">
                    <el-input v-model="searchForm.zhongzimingcheng" placeholder="请输入种子名称" clearable />
                </el-form-item>
                <el-form-item label="品牌">
                    <el-input v-model="searchForm.pinpai" placeholder="请输入品牌" clearable />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="getDataList">查询</el-button>
                    <el-button @click="resetSearch">重置</el-button>
                </el-form-item>
            </el-form>
            
            <el-table :data="dataList" border style="width: 100%" @selection-change="handleSelectionChange" ref="tableRef">
                <el-table-column type="selection" width="55" />
                <el-table-column prop="zhongzimingcheng" label="种子名称" width="150" />
                <el-table-column prop="zhongzipinzhong" label="品种" width="120" />
                <el-table-column prop="pinpai" label="品牌" width="120" />
                <el-table-column prop="fayoutlv" label="发芽率(%)" width="100" />
                <el-table-column prop="kanghandu" label="抗寒度" width="100" />
                <el-table-column prop="chanliangqianli" label="产量潜力" width="120" />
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
                        <el-form-item label="种子名称" prop="zhongzimingcheng">
                            <el-input v-model="form.zhongzimingcheng" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="种子品种">
                            <el-input v-model="form.zhongzipinzhong" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="作物类型">
                            <el-select v-model="form.zuowuleixing" style="width: 100%">
                                <el-option label="粮食" value="粮食" />
                                <el-option label="蔬菜" value="蔬菜" />
                                <el-option label="水果" value="水果" />
                            </el-select>
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="品牌">
                            <el-input v-model="form.pinpai" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="产地">
                            <el-input v-model="form.chandi" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="发芽率">
                            <el-input-number v-model="form.fayoutlv" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="生长周期(天)">
                            <el-input-number v-model="form.shengzhouqi" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="抗寒度">
                            <el-input-number v-model="form.kanghandu" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="产量潜力(kg/亩)">
                            <el-input-number v-model="form.chanliangqianli" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="成熟期">
                            <el-select v-model="form.chengshuqi" style="width: 100%">
                                <el-option label="早熟" value="早熟" />
                                <el-option label="中熟" value="中熟" />
                                <el-option label="晚熟" value="晚熟" />
                            </el-select>
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-form-item label="适宜温度范围">
                    <el-input v-model="form.shiyiwendufanwei" placeholder="如：15-25℃" />
                </el-form-item>
                
                <el-form-item label="描述">
                    <el-input v-model="form.miaoshu" type="textarea" :rows="3" />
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
    name: 'SeedList',
    data() {
        return {
            dataList: [],
            page: 1,
            limit: 10,
            total: 0,
            searchForm: {
                zhongzimingcheng: '',
                pinpai: ''
            },
            selectedRows: [],
            dialogVisible: false,
            isEdit: false,
            form: {
                zhongzimingcheng: '',
                zhongzipinzhong: '',
                zuowuleixing: '',
                pinpai: '',
                chandi: '',
                fayoutlv: null,
                shengzhouqi: null,
                shiyiwendufanwei: '',
                kanghandu: null,
                chanliangqianli: null,
                chengshuqi: '',
                miaoshu: ''
            }
        }
    },
    computed: {
        dialogTitle() {
            return this.isEdit ? '编辑种子信息' : '新增种子信息'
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
            const res = await http.get('seed/page', { params })
            if (res.code === 0) {
                this.dataList = res.data.list
                this.total = res.data.total
            }
        },
        resetSearch() {
            this.searchForm = { zhongzimingcheng: '', pinpai: '' }
            this.getDataList()
        },
        handleAdd() {
            this.isEdit = false
            this.form = {
                zhongzimingcheng: '',
                zhongzipinzhong: '',
                zuowuleixing: '',
                pinpai: '',
                chandi: '',
                fayoutlv: null,
                shengzhouqi: null,
                shiyiwendufanwei: '',
                kanghandu: null,
                chanliangqianli: null,
                chengshuqi: '',
                miaoshu: ''
            }
            this.dialogVisible = true
        },
        handleEdit(row) {
            this.isEdit = true
            this.form = { ...row }
            this.dialogVisible = true
        },
        async handleSubmit() {
            if (!this.form.zhongzimingcheng) {
                this.$message.warning('请输入种子名称')
                return
            }
            
            if (this.isEdit) {
                await http.post('seed/update', this.form)
            } else {
                await http.post('seed/save', this.form)
            }
            this.$message.success('操作成功')
            this.dialogVisible = false
            this.getDataList()
        },
        async handleDelete(row) {
            await this.$confirm('确定删除该种子信息吗？')
            await http.post('seed/delete', { ids: [row.id] })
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
                    '种子名称': row.zhongzimingcheng,
                    '种子品种': row.zhongzipinzhong,
                    '作物类型': row.zuowuleixing,
                    '品牌': row.pinpai,
                    '产地': row.chandi,
                    '发芽率(%)': row.fayoutlv,
                    '生长周期(天)': row.shengzhouqi,
                    '适宜温度范围': row.shiyiwendufanwei,
                    '抗寒度': row.kanghandu,
                    '产量潜力(kg/亩)': row.chanliangqianli,
                    '成熟期': row.chengshuqi,
                    '播种季节': row.bozhongjijie,
                    '种子大小': row.zhongzidaxiao,
                    '种子颜色': row.zhongziyanse,
                    '种子纯度(%)': row.zhongzichundu,
                    '保质期(月)': row.baozhiqi,
                    '认证信息': row.renzhengxinxi,
                    '描述': row.miaoshu
                }))
                
                const ws = XLSX.utils.json_to_sheet(exportData)
                const wb = XLSX.utils.book_new()
                XLSX.utils.book_append_sheet(wb, ws, '种子信息')
                
                const fileName = `种子信息_${new Date().getTime()}.xlsx`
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
