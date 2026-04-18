<template>
    <div class="admin-list-container">
        <el-card>
            <div class="table-header">
                <h3>公告管理</h3>
                <div class="header-actions">
                    <el-button type="success" @click="handleExport" :disabled="selectedRows.length === 0">
                        导出选中({{ selectedRows.length }})
                    </el-button>
                    <el-button type="primary" @click="handleAdd">新增公告</el-button>
                </div>
            </div>
            
            <el-form :inline="true" :model="searchForm" class="search-form">
                <el-form-item label="标题">
                    <el-input v-model="searchForm.title" placeholder="请输入标题" clearable />
                </el-form-item>
                <el-form-item label="分类">
                    <el-select v-model="searchForm.typename" placeholder="请选择分类" clearable>
                        <el-option v-for="item in categoryList" :key="item.id" :label="item.typename" :value="item.typename" />
                    </el-select>
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="getDataList">查询</el-button>
                    <el-button @click="resetSearch">重置</el-button>
                </el-form-item>
            </el-form>
            
            <el-table :data="dataList" border style="width: 100%" @selection-change="handleSelectionChange">
                <el-table-column type="selection" width="55" />
                <el-table-column prop="title" label="标题" width="250" show-overflow-tooltip />
                <el-table-column prop="typename" label="分类" width="120" />
                <el-table-column prop="name" label="发布人" width="120" />
                <el-table-column prop="picture" label="封面图" width="100">
                    <template #default="{row}">
                        <el-image 
                            v-if="row.picture" 
                            :src="getImageUrl(row.picture)" 
                            fit="cover"
                            style="width: 60px; height: 60px; border-radius: 4px; cursor: pointer" 
                            @click="previewImage(row.picture)"
                        />
                    </template>
                </el-table-column>
                <el-table-column prop="clicknum" label="点击数" width="80" />
                <el-table-column prop="thumbsupnum" label="点赞数" width="80" />
                <el-table-column prop="addtime" label="发布时间" width="180">
                    <template #default="{row}">
                        {{ formatDate(row.addtime) }}
                    </template>
                </el-table-column>
                <el-table-column label="操作" fixed="right" width="200">
                    <template #default="{row}">
                        <el-button type="primary" link @click="handleView(row)">查看</el-button>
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
            <el-form :model="form" ref="formRef" label-width="100px">
                <el-form-item label="标题" prop="title">
                    <el-input v-model="form.title" />
                </el-form-item>
                <el-form-item label="分类" prop="typename">
                    <el-select v-model="form.typename" style="width: 100%">
                        <el-option v-for="item in categoryList" :key="item.id" :label="item.typename" :value="item.typename" />
                    </el-select>
                </el-form-item>
                <el-form-item label="发布人">
                    <el-input v-model="form.name" />
                </el-form-item>
                <el-form-item label="简介">
                    <el-input v-model="form.introduction" type="textarea" :rows="2" />
                </el-form-item>
                <el-form-item label="封面图">
                    <el-upload
                        class="cover-uploader"
                        :action="uploadUrl"
                        :show-file-list="false"
                        :on-success="handleCoverSuccess"
                        :headers="uploadHeaders"
                    >
                        <img v-if="form.picture" :src="getImageUrl(form.picture)" class="cover-image" />
                        <div v-else class="cover-uploader-icon">
                            <el-icon :size="28"><Plus /></el-icon>
                            <div class="upload-text">点击上传封面图</div>
                        </div>
                    </el-upload>
                </el-form-item>
                <el-form-item label="内容" prop="content">
                    <div class="editor-wrapper">
                        <QuillEditor 
                            v-model:content="form.content" 
                            contentType="html"
                            :options="editorOptions"
                        />
                    </div>
                </el-form-item>
            </el-form>
            <template #footer>
                <el-button @click="dialogVisible = false">取消</el-button>
                <el-button type="primary" @click="handleSubmit">确定</el-button>
            </template>
        </el-dialog>
        
        <el-dialog v-model="viewVisible" title="公告详情" width="800px">
            <div class="news-detail">
                <h2>{{ viewData.title }}</h2>
                <div class="meta">
                    <span>分类：{{ viewData.typename }}</span>
                    <span>发布人：{{ viewData.name }}</span>
                    <span>发布时间：{{ formatDate(viewData.addtime) }}</span>
                </div>
                <el-image v-if="viewData.picture" :src="getImageUrl(viewData.picture)" style="width: 100%; max-height: 400px; object-fit: cover; margin: 20px 0" />
                <div class="content" v-html="viewData.content"></div>
            </div>
        </el-dialog>
    </div>
</template>

<script>
import { defineComponent } from 'vue'
import http from '@/utils/http.js'
import { QuillEditor } from '@vueup/vue-quill'
import '@vueup/vue-quill/dist/vue-quill.snow.css'
import { ElImageViewer } from 'element-plus'

export default defineComponent({
    name: 'NewsList',
    components: {
        QuillEditor
    },
    data() {
        return {
            dataList: [],
            categoryList: [],
            page: 1,
            limit: 10,
            total: 0,
            selectedRows: [],
            searchForm: {
                title: '',
                typename: ''
            },
            dialogVisible: false,
            viewVisible: false,
            isEdit: false,
            form: {
                title: '',
                typename: '',
                name: '',
                introduction: '',
                picture: '',
                content: ''
            },
            viewData: {},
            uploadUrl: import.meta.env.VITE_API_BASE_URL ? `${import.meta.env.VITE_API_BASE_URL}file/upload` : 'http://localhost:8000/api/file/upload',
            uploadHeaders: {
                'Token': localStorage.getItem('frontToken') || ''
            },
            editorOptions: {
                theme: 'snow',
                placeholder: '请输入内容...',
                modules: {
                    toolbar: [
                        ['bold', 'italic', 'underline', 'strike'],
                        ['blockquote', 'code-block'],
                        [{ 'header': 1 }, { 'header': 2 }],
                        [{ 'list': 'ordered'}, { 'list': 'bullet' }],
                        [{ 'script': 'sub'}, { 'script': 'super' }],
                        [{ 'indent': '-1'}, { 'indent': '+1' }],
                        [{ 'direction': 'rtl' }],
                        [{ 'size': ['small', false, 'large', 'huge'] }],
                        [{ 'header': [1, 2, 3, 4, 5, 6, false] }],
                        [{ 'color': [] }, { 'background': [] }],
                        [{ 'font': [] }],
                        [{ 'align': [] }],
                        ['clean'],
                        ['image']
                    ]
                }
            }
        }
    },
    computed: {
        dialogTitle() {
            return this.isEdit ? '编辑公告' : '新增公告'
        }
    },
    mounted() {
        this.getCategoryList()
        this.getDataList()
    },
    methods: {
        baseUrl: import.meta.env.VITE_APP_BASE_API || '/api',
        getImageUrl(path) {
            if (!path) return ''
            // 如果已经是完整URL，直接返回
            if (path.startsWith('http')) return path
            // 如果是相对路径（以/开头），添加后端地址
            if (path.startsWith('/')) {
                const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'
                const cleanBaseUrl = baseUrl.replace('/api', '')
                return cleanBaseUrl + path
            }
            // 其他情况，添加后端地址
            const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'
            const cleanBaseUrl = baseUrl.replace('/api', '')
            return cleanBaseUrl + '/' + path
        },
        formatDate(date) {
            if (!date) return ''
            const d = new Date(date)
            return d.toLocaleString('zh-CN')
        },
        async getCategoryList() {
            const res = await http.get('newstype/page', { params: { page: 1, limit: 100 } })
            if (res.code === 0) {
                this.categoryList = res.data.list
            }
        },
        async getDataList() {
            const params = { 
                page: this.page, 
                limit: this.limit,
                ...this.searchForm
            }
            const res = await http.get('news/page', { params })
            if (res.code === 0) {
                this.dataList = res.data.list
                this.total = res.data.total
            }
        },
        resetSearch() {
            this.searchForm = { title: '', typename: '' }
            this.getDataList()
        },
        handleSelectionChange(selection) {
            this.selectedRows = selection
        },
        handleAdd() {
            this.isEdit = false
            this.form = {
                title: '',
                typename: '',
                name: localStorage.getItem('adminName') || '',
                introduction: '',
                picture: '',
                content: ''
            }
            this.dialogVisible = true
        },
        handleEdit(row) {
            this.isEdit = true
            this.form = { ...row }
            this.dialogVisible = true
        },
        handleView(row) {
            this.viewData = row
            this.viewVisible = true
        },
        previewImage(imageUrl) {
            if (!imageUrl) return
            const fullUrl = this.getImageUrl(imageUrl)
            ElImageViewer({
                urlList: [fullUrl]
            })
        },
        handleCoverSuccess(res) {
            if (res.code === 0) {
                // 后端返回的是相对路径，需要转换为完整URL
                let imageUrl = res.data.url
                if (imageUrl && !imageUrl.startsWith('http')) {
                    // 如果是相对路径，添加后端地址
                    const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'
                    // 移除 /api 前缀（如果有）
                    const cleanBaseUrl = baseUrl.replace('/api', '')
                    imageUrl = cleanBaseUrl + imageUrl
                }
                this.form.picture = imageUrl
                this.$message.success('上传成功')
            } else {
                this.$message.error(res.msg || '上传失败')
            }
        },
        async handleSubmit() {
            if (!this.form.title || !this.form.content) {
                this.$message.warning('请填写标题和内容')
                return
            }
            
            if (this.isEdit) {
                await http.post('news/update', this.form)
            } else {
                await http.post('news/save', this.form)
            }
            this.$message.success('操作成功')
            this.dialogVisible = false
            this.getDataList()
        },
        async handleDelete(row) {
            await this.$confirm('确定删除该公告吗？')
            await http.post('news/delete', { ids: [row.id] })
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
                    '标题': row.title,
                    '分类': row.typename,
                    '发布人': row.name,
                    '简介': row.introduction,
                    '点击数': row.clicknum,
                    '点赞数': row.thumbsupnum,
                    '收藏数': row.storeupnum,
                    '发布时间': this.formatDate(row.addtime)
                }))
                
                const ws = XLSX.utils.json_to_sheet(exportData)
                const wb = XLSX.utils.book_new()
                XLSX.utils.book_append_sheet(wb, ws, '公告管理')
                
                const fileName = `公告管理_${new Date().getTime()}.xlsx`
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

.upload-cover {
    width: 200px;
    height: 150px;
    border: 2px dashed #d9d9d9;
    border-radius: 6px;
    cursor: pointer;
    overflow: hidden;
    position: relative;
    transition: all 0.3s;
}

.upload-cover:hover {
    border-color: #409eff;
}

.cover-image {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

.cover-uploader-icon {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: #8c939d;
    background: #fafafa;
}

.cover-uploader-icon .el-icon {
    margin-bottom: 8px;
}

.upload-text {
    font-size: 12px;
    color: #999;
}

.news-detail h2 {
    margin: 0 0 15px;
    font-size: 24px;
    color: #333;
}

.meta {
    display: flex;
    gap: 20px;
    color: #999;
    font-size: 14px;
    margin-bottom: 20px;
}

.content {
    line-height: 1.8;
    color: #333;
    font-size: 16px;
    white-space: pre-wrap;
}

.editor-wrapper {
    width: 100%;
}

.editor-wrapper :deep(.ql-editor) {
    min-height: 300px;
    max-height: 500px;
}

.editor-wrapper :deep(.ql-container) {
    font-size: 14px;
}
</style>
