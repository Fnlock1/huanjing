<template>
	<div>
		<!-- 上传文件组件 -->
		<el-upload v-if="type==1" ref="upload" :action="getActionUrl" list-type="picture-card" :multiple="multiple" :limit="limit"
			:headers="myHeaders" :file-list="fileList" :on-exceed="handleExceed" :on-preview="handleUploadPreview"
			:on-remove="handleRemove" :on-success="handleUploadSuccess" :on-error="handleUploadErr"
			:before-upload="handleBeforeUpload" :on-change="handleChange">
			<i class="el-icon-plus"></i>
			<div slot="tip" class="el-upload__tip" style="color:#838fa1;">{{tip}}</div>
		</el-upload>
		<el-upload v-else drag ref="upload" :action="getActionUrl" :multiple="multiple" :limit="limit"
			:headers="myHeaders" :file-list="fileList" :on-exceed="handleExceed" :on-preview="handleUploadPreview"
			:on-remove="handleRemove" :on-success="handleUploadSuccess" :on-error="handleUploadErr"
			:before-upload="handleBeforeUpload" :on-change="handleChange">
			<i class="el-icon-upload"></i>
			<div class="el-upload__text">将文件拖到此处，或<em>点击上传</em></div>
			<div slot="tip" class="el-upload__tip" style="color:#838fa1;">{{tip}}</div>
		</el-upload>
		<el-dialog :visible.sync="dialogVisible" size="tiny" append-to-body>
			<img width="100%" v-if="type==1" :src="dialogImageUrl" alt>
			<video width="100%" v-if="type==2" :src="dialogImageUrl" controls></video>
		</el-dialog>
	</div>
</template>

<script>
import { ElImageViewer } from 'element-plus'

export default {
	name: 'FileUpload',
	props: {
		tip: {
			type: String,
			default: '点击上传文件'
		},
		action: {
			type: String,
			default: ''
		},
		/* 文件最大个数 */
		limit: {
			type: [String, Number],
			default: 9
		},
		/* 文件列表 */
		fileUrls: {
			type: String,
			default: ''
		},
		/* 是否可以多选 */
		multiple: {
			type: Boolean,
			default: true
		},
		/* 上传类型 1 图片 2 视频 */
		type: {
			type: Number,
			default: 1
		}
	},
	data() {
		return {
			dialogImageUrl: '',
			dialogVisible: false,
			fileList: [],
			myHeaders: {
				'Token': localStorage.getItem('frontToken')
			}
		}
	},
	computed: {
		getActionUrl() {
			// 如果 action 已经是完整URL，直接返回
			if (this.action.startsWith('http')) {
				return this.action
			}
			// 否则拼接 baseUrl
			return this.$config.baseUrl + this.action
		}
	},
	watch: {
		fileUrls(val, oldVal) {
			console.log('fileUrls变化:', oldVal, '->', val)
			// 只在初始化或值真正变化时才更新
			if (val && typeof val === 'string') {
				// 如果已经有fileList且val没有变化，不重新初始化
				if (oldVal === val && this.fileList.length > 0) {
					return
				}
				
				const newFileList = []
				// 处理单个URL或逗号分隔的多个URL
				let fileUrls = val.split(',')
				for (let i = 0; i < fileUrls.length; i++) {
					let url = fileUrls[i].trim()
					if (url) {
						// 确保URL是完整路径
						let fullUrl = url
						if (!url.startsWith('http')) {
							// 获取基础URL（去掉/api部分）
							const baseUrl = this.$config.baseUrl
							const cleanBaseUrl = baseUrl.replace(/\/api\/?$/, '')
							fullUrl = cleanBaseUrl + url
						}
						newFileList.push({
							name: url,
							url: fullUrl
						})
					}
				}
				this.fileList = newFileList
				console.log('更新fileList:', this.fileList)
			} else {
				this.fileList = []
			}
		}
	},
	mounted() {
		if (this.fileUrls && typeof this.fileUrls === 'string') {
			this.fileList = []
			let fileUrls = this.fileUrls.split(',')
			for (let i = 0; i < fileUrls.length; i++) {
				let url = fileUrls[i].trim()
				if (url) {
					// 确保URL是完整路径
					let fullUrl = url
					if (!url.startsWith('http')) {
						// 获取基础URL（去掉/api部分）
						const baseUrl = this.$config.baseUrl
						const cleanBaseUrl = baseUrl.replace(/\/api\/?$/, '')
						fullUrl = cleanBaseUrl + url
					}
					this.fileList.push({
						name: url,
						url: fullUrl
					})
				}
			}
		}
	},
	methods: {
		/* 上传前验证 */
		handleBeforeUpload(file) {
			if (this.type == 1) {
				const isJPG = file.type === 'image/jpeg' || file.type === 'image/png' || file.type === 'image/gif' || file.type === 'image/jpg'
				const isLt2M = file.size / 1024 / 1024 < 2
				if (!isJPG) {
					this.$message.error('上传图片只能是 JPG/PNG/GIF 格式!')
					return false
				}
				if (!isLt2M) {
					this.$message.error('上传图片大小不能超过 2MB!')
					return false
				}
			} else if (this.type == 2) {
				const isMP4 = file.type === 'video/mp4'
				const isLt50M = file.size / 1024 / 1024 < 50
				if (!isMP4) {
					this.$message.error('上传视频只能是 MP4 格式!')
					return false
				}
				if (!isLt50M) {
					this.$message.error('上传视频大小不能超过 50MB!')
					return false
				}
			}
			return true
		},
		/* 文件超出个数限制时的钩子 */
		handleExceed(files, fileList) {
			this.$message.warning(`当前限制选择 ${this.limit} 个文件，本次选择了 ${files.length} 个文件，共选择了 ${files.length + fileList.length} 个文件`)
		},
		/* 文件状态改变时的钩子 */
		handleChange(file, fileList) {
			console.log('文件状态变化:', file.status, file)
			// 只在上传成功时更新fileList和触发事件
			if (file.status === 'success' && file.response) {
				console.log('上传成功，response:', file.response)
				if (file.response.code === 0) {
					const fileUrl = file.response.data.url
					const fullUrl = fileUrl.startsWith('http') ? fileUrl : this.$config.baseUrl.replace(/\/api\/?$/, '') + fileUrl
					
					// 更新fileList
					const newFileList = fileList.map(item => {
						if (item.uid === file.uid) {
							return {
								...item,
								url: fullUrl,
								name: file.response.data.name
							}
						}
						return item
					})
					
					this.$nextTick(() => {
						this.fileList = newFileList
						console.log('更新后的fileList:', this.fileList)
					})
					
					// 触发change事件，传递URL给父组件
					this.$emit('change', fileUrl)
					console.log('触发change事件，URL:', fileUrl)
				}
			} else if (file.status === 'uploading') {
				// 上传中，更新fileList但不触发change事件
				this.fileList = fileList
			}
		},
		/* 文件列表移除文件时的钩子 */
		handleRemove(file, fileList) {
			this.fileList = fileList
			this.$emit('change', this.fileList.map(item => item.name).join(','))
		},
		/* 点击文件列表中已上传的文件时的钩子 */
		handleUploadPreview(file) {
			// 使用 Element Plus 的 ImageViewer 进行预览
			const fullUrl = file.url
			ElImageViewer({
				urlList: [fullUrl]
			})
		},
		/* 文件上传成功时的钩子 */
		handleUploadSuccess(res, file, fileList) {
			console.log('=== handleUploadSuccess 被调用 ===')
			console.log('上传成功响应:', res)
			console.log('当前file:', file)
			console.log('当前fileList:', fileList)
			console.log('res的类型:', typeof res)
			console.log('res的内容:', JSON.stringify(res))
			if (res.code == 0) {
				this.$message.success('上传成功')
				// 使用后端返回的URL
				const fileUrl = res.data.url
				console.log('文件URL:', fileUrl)
				console.log('文件名:', res.data.name)
				console.log('文件URL:', fileUrl)
				
				// 拼接完整的预览URL
				let fullUrl = fileUrl
				if (!fileUrl.startsWith('http')) {
					// 获取基础URL（去掉/api部分）
					const baseUrl = this.$config.baseUrl
					const cleanBaseUrl = baseUrl.replace(/\/api\/?$/, '')
					fullUrl = cleanBaseUrl + fileUrl
				}
				console.log('完整URL:', fullUrl)
				
				// 重新构建fileList，确保响应式更新
				const newFileList = fileList.map(item => {
					if (item.uid === file.uid || item.name === file.name) {
						return {
							...item,
							url: fullUrl,
							name: res.data.name
						}
					}
					return item
				})
				
				// 使用$nextTick确保DOM更新
				this.$nextTick(() => {
					this.fileList = newFileList
					console.log('更新后的fileList:', this.fileList)
				})
				
				// 返回URL给父组件（相对路径）
				this.$emit('change', fileUrl)
			} else {
				this.$message.error(res.msg || '上传失败')
			}
		},
		/* 文件上传失败时的钩子 */
		handleUploadErr(err, file, fileList) {
			console.error('=== handleUploadErr 被调用 ===')
			console.error('错误信息:', err)
			console.error('文件:', file)
			console.error('fileList:', fileList)
			console.error('error response:', err.response)
			console.error('error status:', err.status)
			this.$message.error('上传失败')
		}
	}
}
</script>

<style scoped>
.el-upload__tip {
	line-height: 1.2;
}

.el-upload--picture-card {
	background: transparent !important;
	border: none !important;
}

.el-upload-list--picture-card .el-upload-list__item {
	background: transparent;
}

/* 拖拽上传区域样式 */
.el-upload.el-upload--text {
	background: transparent;
	border: none;
}

.el-upload.el-upload--text .el-upload__text {
	color: #838fa1;
}
</style>
