<template>
    <div class="admin-list-container">
        <el-card>
            <div class="table-header">
                <h3>气候数据管理</h3>
                <div class="header-actions">
                    <el-button type="success" @click="handleExport" :disabled="selectedRows.length === 0">
                        导出选中({{ selectedRows.length }})
                    </el-button>
                    <el-button type="primary" @click="handleAdd">新增数据</el-button>
                </div>
            </div>
            
            <el-form :inline="true" :model="searchForm" class="search-form">
                <el-form-item label="时间范围">
                    <el-date-picker
                        v-model="dateRange"
                        type="datetimerange"
                        range-separator="至"
                        start-placeholder="开始时间"
                        end-placeholder="结束时间"
                        value-format="YYYY-MM-DD HH:mm:ss"
                    />
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="getDataList">查询</el-button>
                    <el-button @click="resetSearch">重置</el-button>
                </el-form-item>
            </el-form>
            
            <el-table :data="dataList" border style="width: 100%" @selection-change="handleSelectionChange" ref="tableRef">
                <el-table-column type="selection" width="55" />
                <el-table-column prop="dangdishijian" label="当地时间" width="180">
                    <template #default="{row}">
                        {{ formatDate(row.dangdishijian) }}
                    </template>
                </el-table-column>
                <el-table-column prop="dimianwendu" label="地面温度(℃)" width="120" />
                <el-table-column prop="xiangduishidu" label="相对湿度(%)" width="120" />
                <el-table-column prop="pingjunfengsu" label="风速(m/s)" width="100" />
                <el-table-column prop="fengxiang" label="风向" width="100" />
                <el-table-column prop="qixiangzhandaqiya" label="气压(hPa)" width="120" />
                <el-table-column prop="teshutianqi" label="特殊天气" width="120" />
                <el-table-column prop="nengjiandu" label="能见度" width="100" />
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
        
        <el-dialog v-model="dialogVisible" :title="dialogTitle" width="700px">
            <el-form :model="form" :rules="rules" ref="formRef" label-width="120px">
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="当地时间" prop="dangdishijian">
                            <el-date-picker
                                v-model="form.dangdishijian"
                                type="datetime"
                                placeholder="选择日期时间"
                                value-format="YYYY-MM-DD HH:mm:ss"
                                style="width: 100%"
                            />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="地面温度">
                            <el-input-number v-model="form.dimianwendu" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="气象站气压">
                            <el-input-number v-model="form.qixiangzhandaqiya" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="海平面气压">
                            <el-input-number v-model="form.haipingmiandaqiya" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="相对湿度">
                            <el-input-number v-model="form.xiangduishidu" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="平均风速">
                            <el-input-number v-model="form.pingjunfengsu" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="风向">
                            <el-input v-model="form.fengxiang" placeholder="如：东北风" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="露点温度">
                            <el-input-number v-model="form.ludianwendu" :precision="2" style="width: 100%" />
                        </el-form-item>
                    </el-col>
                </el-row>
                
                <el-form-item label="特殊天气">
                    <el-input v-model="form.teshutianqi" placeholder="如：霾、雾、沙尘" />
                </el-form-item>
                
                <el-form-item label="重要天气">
                    <el-input v-model="form.zhongyaotianqi" placeholder="如：阵雨、雷阵雨" />
                </el-form-item>
                
                <el-row :gutter="20">
                    <el-col :span="12">
                        <el-form-item label="总云量">
                            <el-input v-model="form.zongyunliang" />
                        </el-form-item>
                    </el-col>
                    <el-col :span="12">
                        <el-form-item label="能见度">
                            <el-input v-model="form.nengjiandu" />
                        </el-form-item>
                    </el-col>
                </el-row>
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
    name: 'QihoushujuList',
    data() {
        return {
            dataList: [],
            page: 1,
            limit: 10,
            total: 0,
            dateRange: [],
            searchForm: {},
            selectedRows: [],
            dialogVisible: false,
            isEdit: false,
            form: {
                dangdishijian: '',
                dimianwendu: null,
                qixiangzhandaqiya: null,
                haipingmiandaqiya: null,
                xiangduishidu: null,
                fengxiang: '',
                teshutianqi: '',
                pingjunfengsu: null,
                zhongyaotianqi: '',
                zongyunliang: '',
                nengjiandu: '',
                ludianwendu: null
            },
            rules: {
                dangdishijian: [{ required: true, message: '请选择时间', trigger: 'change' }]
            }
        }
    },
    computed: {
        dialogTitle() {
            return this.isEdit ? '编辑气候数据' : '新增气候数据'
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
                limit: this.limit
            }
            if (this.dateRange && this.dateRange.length === 2) {
                params.dangdishijianstart = this.dateRange[0]
                params.dangdishijianend = this.dateRange[1]
            }
            const res = await http.get('qihoushuju/page', { params })
            if (res.code === 0) {
                this.dataList = res.data.list
                this.total = res.data.total
            }
        },
        resetSearch() {
            this.dateRange = []
            this.searchForm = {}
            this.getDataList()
        },
        handleAdd() {
            this.isEdit = false
            this.form = {
                dangdishijian: new Date().toISOString().slice(0, 19).replace('T', ' '),
                dimianwendu: null,
                qixiangzhandaqiya: null,
                haipingmiandaqiya: null,
                xiangduishidu: null,
                fengxiang: '',
                teshutianqi: '',
                pingjunfengsu: null,
                zhongyaotianqi: '',
                zongyunliang: '',
                nengjiandu: '',
                ludianwendu: null
            }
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
                    await http.post('qihoushuju/update', this.form)
                } else {
                    await http.post('qihoushuju/save', this.form)
                }
                this.$message.success('操作成功')
                this.dialogVisible = false
                this.getDataList()
            })
        },
        async handleDelete(row) {
            await this.$confirm('确定删除该数据吗？')
            await http.post('qihoushuju/delete', { ids: [row.id] })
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
                    '当地时间': this.formatDate(row.dangdishijian),
                    '地面温度(℃)': row.dimianwendu,
                    '气象站气压(hPa)': row.qixiangzhandaqiya,
                    '海平面气压(hPa)': row.haipingmiandaqiya,
                    '相对湿度(%)': row.xiangduishidu,
                    '风向': row.fengxiang,
                    '特殊天气': row.teshutianqi,
                    '平均风速(m/s)': row.pingjunfengsu,
                    '重要天气': row.zhongyaotianqi,
                    '总云量': row.zongyunliang,
                    '能见度': row.nengjiandu,
                    '露点温度(℃)': row.ludianwendu
                }))
                
                const ws = XLSX.utils.json_to_sheet(exportData)
                const wb = XLSX.utils.book_new()
                XLSX.utils.book_append_sheet(wb, ws, '气候数据')
                
                const fileName = `气候数据_${new Date().getTime()}.xlsx`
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
