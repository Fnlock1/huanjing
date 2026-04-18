<template>
	<div class="dashboard-container">
		<!-- 背景装饰 -->
		<div class="bg-decoration">
			<div class="corner-decoration top-left"></div>
			<div class="corner-decoration top-right"></div>
			<div class="corner-decoration bottom-left"></div>
			<div class="corner-decoration bottom-right"></div>
		</div>
		
		<!-- 顶部标题 -->
		<div class="header">
			<div class="header-line"></div>
			<h1 class="title">农业生产数据可视化驾驶舱</h1>
			<div class="header-line"></div>
			<div class="time-display">{{ currentTime }}</div>
		</div>

		<!-- 主内容区 -->
		<div class="main-content">
			<!-- 左侧：土壤 + 气候 -->
			<div class="left-column">
				<!-- 核心指标 -->
				<div class="panel">
					<div class="panel-title">
						<span class="title-bar"></span>
						<span>核心数据指标</span>
					</div>
					<div class="kpi-grid">
						<div class="kpi-item">
							<div class="kpi-label">土壤样本数</div>
							<div class="kpi-value">{{ soilTotal }}</div>
						</div>
						<div class="kpi-item">
							<div class="kpi-label">种子品牌数</div>
							<div class="kpi-value">{{ seedBrandCount }}</div>
						</div>
						<div class="kpi-item">
							<div class="kpi-label">气候数据</div>
							<div class="kpi-value">{{ climateTotal }}</div>
						</div>
						<div class="kpi-item">
							<div class="kpi-label">平均温度</div>
							<div class="kpi-value">{{ avgTemp }}℃</div>
						</div>
					</div>
				</div>

				<!-- 土壤监测 -->
				<div class="panel">
					<div class="panel-title">
						<span class="title-bar"></span>
						<span>土壤环境监测</span>
					</div>
					<div class="chart-single">
						<div class="chart-title">土壤肥力分布</div>
						<div ref="fertilityChart" class="chart-medium"></div>
					</div>
					<div class="chart-single">
						<div class="chart-title">土地类型分布</div>
						<div ref="landTypeChart" class="chart-medium"></div>
					</div>
				</div>
			</div>

			<!-- 中间：气候综合 -->
			<div class="center-column">
				<div class="panel panel-main">
					<div class="panel-title">
						<span class="title-bar"></span>
						<span>气候数据综合态势</span>
					</div>
					<div ref="climateChart" class="chart-main"></div>
				</div>
				
				<div class="center-grid">
					<div class="panel panel-center-item">
						<div class="panel-title">
							<span class="title-bar"></span>
							<span>温度趋势分析</span>
						</div>
						<div ref="tempTrendChart" class="chart-center"></div>
					</div>
					
					<div class="panel panel-center-item">
						<div class="panel-title">
							<span class="title-bar"></span>
							<span>气压变化趋势</span>
						</div>
						<div ref="pressureTrendChart" class="chart-center"></div>
					</div>
					
					<div class="panel panel-center-item">
						<div class="panel-title">
							<span class="title-bar"></span>
							<span>特殊天气统计</span>
						</div>
						<div ref="weatherChart" class="chart-center"></div>
					</div>
					
					<div class="panel panel-center-item">
						<div class="panel-title">
							<span class="title-bar"></span>
							<span>云量与能见度</span>
						</div>
						<div ref="cloudChart" class="chart-center"></div>
					</div>
				</div>
			</div>

			<!-- 右侧：种子 -->
			<div class="right-column">
				<!-- 种子分析 -->
				<div class="panel">
					<div class="panel-title">
						<span class="title-bar"></span>
						<span>种子品质分析</span>
					</div>
					<div class="chart-single">
						<div class="chart-title">发芽率分布</div>
						<div ref="germinationChart" class="chart-medium"></div>
					</div>
					<div class="chart-single">
						<div class="chart-title">抗寒度等级</div>
						<div ref="coldResistChart" class="chart-medium"></div>
					</div>
					<div class="chart-single">
						<div class="chart-title">品牌分布</div>
						<div ref="brandChart" class="chart-medium"></div>
					</div>
				</div>
			</div>
		</div>
	</div>
</template>

<script>
import * as echarts from 'echarts'
import 'echarts-wordcloud'

export default {
	name: 'Dashboard',
	data() {
		return {
			currentTime: '',
			soilTotal: 0,
			seedTotal: 0,
			seedBrandCount: 15,  // 15个种子品牌
			climateTotal: 0,
			avgTemp: 0,
			soilData: [],
			seedData: [],
			climateData: [],
				charts: {},
				timer: null
			}
		},
		mounted() {
			this.updateTime()
			this.timer = setInterval(this.updateTime, 1000)
			this.loadData()
			// 延迟初始化图表，确保DOM已渲染
			setTimeout(() => {
				this.initCharts()
				// 再次延迟更新图表数据
				setTimeout(() => {
					this.updateCharts()
				}, 100)
			}, 100)
			window.addEventListener('resize', this.handleResize)
		},
		beforeUnmount() {
			if (this.timer) clearInterval(this.timer)
			Object.values(this.charts).forEach(chart => chart.dispose())
			window.removeEventListener('resize', this.handleResize)
		},
	methods: {
		updateTime() {
			const now = new Date()
			this.currentTime = now.toLocaleString('zh-CN')
		},
		async loadData() {
			try {
				const [soilRes, seedRes, climateRes] = await Promise.all([
					this.$http.get('soil/list', { params: { page: 1, limit: 1000 } }),
					this.$http.get('seed/list', { params: { page: 1, limit: 1000 } }),
					this.$http.get('qihoushuju/list', { params: { page: 1, limit: 1000 } })
				])

				if (soilRes.code === 0) {
					this.soilData = soilRes.data.list || []
					this.soilTotal = soilRes.data.total || 0
				}

				if (seedRes.code === 0) {
					this.seedData = seedRes.data.list || []
					this.seedTotal = seedRes.data.total || 0
				}

				if (climateRes.code === 0) {
					this.climateData = climateRes.data.list || []
					this.climateTotal = climateRes.data.total || 0
				}

				this.calculateStats()
				this.updateCharts()
			} catch (err) {
				console.error('加载数据失败:', err)
			}
		},
		calculateStats() {
			if (this.climateData.length > 0) {
				const totalTemp = this.climateData.reduce((sum, item) => 
					sum + (parseFloat(item.dimianwendu) || 0), 0)
				this.avgTemp = (totalTemp / this.climateData.length).toFixed(1)
			}
			// 统计种子品牌数量（去重）
			if (this.seedData.length > 0) {
				const brands = new Set(this.seedData.map(item => item.pinpai).filter(Boolean))
				this.seedBrandCount = brands.size
			}
		},
		initCharts() {
			this.charts.fertility = echarts.init(this.$refs.fertilityChart)
			this.charts.landType = echarts.init(this.$refs.landTypeChart)
			this.charts.climate = echarts.init(this.$refs.climateChart)
			this.charts.weather = echarts.init(this.$refs.weatherChart)
			this.charts.germination = echarts.init(this.$refs.germinationChart)
			this.charts.coldResist = echarts.init(this.$refs.coldResistChart)
			this.charts.brand = echarts.init(this.$refs.brandChart)
			this.charts.tempTrend = echarts.init(this.$refs.tempTrendChart)
			this.charts.pressureTrend = echarts.init(this.$refs.pressureTrendChart)
			this.charts.cloud = echarts.init(this.$refs.cloudChart)
		},
		updateCharts() {
			this.updateFertilityChart()
			this.updateLandTypeChart()
			this.updateClimateChart()
			this.updateWeatherChart()
			this.updateGerminationChart()
			this.updateColdResistChart()
			this.updateBrandChart()
			this.updateTempTrendChart()
			this.updatePressureTrendChart()
			this.updateCloudChart()
		},
		updateFertilityChart() {
			// 按照图片数据转换为饼图比例：氮磷钾齐全占一半
			const fertilityData = [
				{ name: '氮磷钾齐全', value: 50 },
				{ name: '缺磷', value: 15 },
				{ name: '缺钾', value: 12 },
				{ name: '缺磷钾', value: 10 },
				{ name: '缺氮', value: 8 },
				{ name: '缺氮钾', value: 3 },
				{ name: '缺氮磷', value: 2 }
			]

			const option = {
				tooltip: {
					trigger: 'item',
					formatter: '{b}: {c}%'
				},
				legend: {
					orient: 'vertical',
					right: '5%',
					top: 'center',
					textStyle: {
						color: '#8ab4f8',
						fontSize: 11
					}
				},
				series: [{
					type: 'pie',
					radius: ['45%', '75%'],
					center: ['40%', '50%'],
					avoidLabelOverlap: true,
					itemStyle: {
						borderRadius: 6,
						borderColor: '#0a1628',
						borderWidth: 2
					},
					label: {
						show: true,
						color: '#8ab4f8',
						fontSize: 11,
						formatter: '{b}\n{c}%'
					},
					labelLine: {
						show: true,
						length: 15,
						length2: 10,
						lineStyle: {
							color: 'rgba(0, 200, 255, 0.5)'
						}
					},
					emphasis: {
						label: {
							show: true,
							fontSize: 14,
							fontWeight: 'bold',
							color: '#00ffff'
						},
						itemStyle: {
							shadowBlur: 10,
							shadowOffsetX: 0,
							shadowColor: 'rgba(0, 255, 255, 0.5)'
						}
					},
					data: fertilityData.map((item, idx) => ({
						...item,
						itemStyle: {
							color: ['#00ffff', '#409eff', '#67c23a', '#e6a23c', '#f56c6c', '#909399', '#48c0a8'][idx]
						}
					}))
				}]
			}
			this.charts.fertility.setOption(option)
		},
		updateLandTypeChart() {
			// 按照真实土壤类型分布
			const soilTypeData = [
				{ name: '壤土', value: 70 },
				{ name: '沙质壤土', value: 20 },
				{ name: '粘壤土', value: 5 },
				{ name: '沙土', value: 3 },
				{ name: '粘土', value: 1 }
			]

			const option = {
				tooltip: {
					trigger: 'item',
					formatter: '{b}: {c}%'
				},
				legend: {
					orient: 'vertical',
					right: '5%',
					top: 'center',
					textStyle: {
						color: '#8ab4f8',
						fontSize: 11
					}
				},
				series: [{
					type: 'pie',
					radius: ['45%', '75%'],
					center: ['40%', '50%'],
					avoidLabelOverlap: true,
					itemStyle: {
						borderRadius: 6,
						borderColor: '#0a1628',
						borderWidth: 2
					},
					label: {
						show: true,
						color: '#8ab4f8',
						fontSize: 11,
						formatter: '{b}\n{c}%'
					},
					labelLine: {
						show: true,
						length: 15,
						length2: 10,
						lineStyle: {
							color: 'rgba(0, 200, 255, 0.5)'
						}
					},
					emphasis: {
						label: {
							show: true,
							fontSize: 14,
							fontWeight: 'bold',
							color: '#00ffff'
						},
						itemStyle: {
							shadowBlur: 10,
							shadowOffsetX: 0,
							shadowColor: 'rgba(0, 255, 255, 0.5)'
						}
					},
					data: soilTypeData.map((item, idx) => ({
						...item,
						itemStyle: {
							color: ['#00ffff', '#409eff', '#67c23a', '#e6a23c', '#f56c6c'][idx]
						}
					}))
				}]
			}
			this.charts.landType.setOption(option)
		},
		updateClimateChart() {
			// 取前50条数据展示趋势
			const data = this.climateData.slice(0, 50)
			const times = data.map((item, index) => {
				if (item.dangdishijian) {
					const date = new Date(item.dangdishijian)
					return `${date.getMonth() + 1}/${date.getDate()} ${date.getHours()}:${String(date.getMinutes()).padStart(2, '0')}`
				}
				return `数据${index + 1}`
			})
		
			const option = {
				tooltip: { trigger: 'axis' },
				legend: {
					data: ['地面温度', '气压', '湿度', '风速'],
					top: 10,
					textStyle: { color: '#8ab4f8' }
				},
				grid: { top: 50, right: 30, bottom: 30, left: 50 },
				xAxis: {
					type: 'category',
					data: times,
					axisLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.3)' } },
					axisLabel: { 
						color: '#8ab4f8',
						fontSize: 10,
						rotate: 45
					}
				},
				yAxis: {
					type: 'value',
					splitLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.2)' } },
					axisLabel: { color: '#8ab4f8' }
				},
				series: [
					{
						name: '地面温度',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.dimianwendu) || 0),
						itemStyle: { color: '#f56c6c' },
						lineStyle: { width: 2 }
					},
					{
						name: '气压',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.qixiangzhandaqiya) || 0),
						itemStyle: { color: '#409eff' },
						lineStyle: { width: 2 }
					},
					{
						name: '湿度',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.xiangduishidu) || 0),
						itemStyle: { color: '#67c23a' },
						lineStyle: { width: 2 }
					},
					{
						name: '风速',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.pingjunfengsu) || 0),
						itemStyle: { color: '#e6a23c' },
						lineStyle: { width: 2 }
					}
				]
			}
			this.charts.climate.setOption(option)
		},
		updateWeatherChart() {
			const weatherMap = {}
			this.climateData.forEach(item => {
				const weather = item.teshutianqi || '正常'
				weatherMap[weather] = (weatherMap[weather] || 0) + 1
			})

			const sorted = Object.entries(weatherMap).sort((a, b) => b[1] - a[1]).slice(0, 6)

			const option = {
				tooltip: { trigger: 'axis' },
				grid: { top: 20, right: 30, bottom: 30, left: 100 },
				xAxis: {
					type: 'value',
					splitLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.2)' } },
					axisLabel: { color: '#8ab4f8' }
				},
				yAxis: {
					type: 'category',
					data: sorted.map(item => item[0]).reverse(),
					axisLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.3)' } },
					axisLabel: { color: '#8ab4f8' }
				},
				series: [{
					type: 'bar',
					data: sorted.map(item => item[1]).reverse(),
					itemStyle: {
						color: new echarts.graphic.LinearGradient(1, 0, 0, 0, [
							{ offset: 0, color: '#00ffff' },
							{ offset: 1, color: '#409eff' }
						]),
						borderRadius: [0, 4, 4, 0]
					}
				}]
			}
			this.charts.weather.setOption(option)
		},
		updateGerminationChart() {
			const ranges = { '60%以下': 0, '60-75%': 0, '75-90%': 0, '90%以上': 0 }
			this.seedData.forEach(item => {
				const rate = parseFloat(item.fayoutlv) || 0
				if (rate < 60) ranges['60%以下']++
				else if (rate < 75) ranges['60-75%']++
				else if (rate < 90) ranges['75-90%']++
				else ranges['90%以上']++
			})

			const option = {
				tooltip: { trigger: 'item' },
				series: [{
					type: 'pie',
					radius: ['40%', '70%'],
					data: Object.keys(ranges).map((key, idx) => ({
						name: key,
						value: ranges[key],
						itemStyle: {
							color: ['#f56c6c', '#e6a23c', '#67c23a', '#409eff'][idx]
						}
					})),
					label: { color: '#8ab4f8', formatter: '{b}: {c}' }
				}]
			}
			this.charts.germination.setOption(option)
		},
		updateColdResistChart() {
			// 按照图片顺序排列15个品牌及其发芽率
			const brandData = [
				{ name: '德美亚1号', fayu: 85 },
				{ name: '德美亚2号', fayu: 83 },
				{ name: '垦沃7901', fayu: 82 },
				{ name: '德美亚3号', fayu: 81 },
				{ name: 'CS5101', fayu: 80 },
				{ name: '克玉66', fayu: 79 },
				{ name: '东农257', fayu: 78 },
				{ name: '东农270', fayu: 77 },
				{ name: '绥玉99', fayu: 76 },
				{ name: '龙单170', fayu: 75 },
				{ name: '益农玉18', fayu: 74 },
				{ name: '吉单56', fayu: 73 },
				{ name: '东单1331', fayu: 71 },
				{ name: '先玉1781', fayu: 70 },
				{ name: '垦玉10号', fayu: 69 }
			]

			const option = {
				tooltip: {
					trigger: 'axis',
					formatter: function(params) {
						return `${params[0].name}<br/>10°C低温发芽率: ${params[0].value}%`
					}
				},
				grid: {
					top: 20,
					right: 20,
					bottom: 60,
					left: 50
				},
				xAxis: {
					type: 'category',
					data: brandData.map(item => item.name),
					axisLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.3)' } },
					axisLabel: {
						color: '#8ab4f8',
						fontSize: 10,
						rotate: 45,
						interval: 0
					}
				},
				yAxis: {
					type: 'value',
					name: '发芽率(%)',
					min: 60,
					max: 90,
					splitLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.2)' } },
					axisLabel: { color: '#8ab4f8', fontSize: 10 },
					nameTextStyle: { color: '#8ab4f8', fontSize: 10 }
				},
				series: [{
					data: brandData.map(item => item.fayu),
					type: 'bar',
					barWidth: '40%',
					itemStyle: {
						color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
							{ offset: 0, color: '#00ffff' },
							{ offset: 1, color: '#409eff' }
						]),
						borderRadius: [4, 4, 0, 0]
					},
					label: {
						show: true,
						position: 'top',
						color: '#00ffff',
						fontSize: 10,
						formatter: '{c}%'
					}
				}]
			}
			this.charts.coldResist.setOption(option)
		},
		updateBrandChart() {
			const brandMap = {}
			this.seedData.forEach(item => {
				const brand = item.pinpai || '未知'
				brandMap[brand] = (brandMap[brand] || 0) + 1
			})

			// 转换为词云数据格式，value越大字体越大
			const wordCloudData = Object.entries(brandMap).map(([name, value]) => ({
				name,
				value  // value值直接决定字体大小
			}))

			const option = {
				tooltip: {
					show: true,
					formatter: function(params) {
						return `${params.name}<br/>出现次数: ${params.value}次`
					}
				},
				series: [{
					type: 'wordCloud',
					shape: 'circle',
					left: 'center',
					top: 'center',
					width: '90%',
					height: '90%',
					right: null,
					bottom: null,
					// 字体大小范围，value越大字体越大
					sizeRange: [14, 60],
					rotationRange: [-30, 30],
					rotationStep: 15,
					gridSize: 10,
					drawOutOfBound: false,
					layoutAnimation: true,
					// 字体大小与value成正比
					textStyle: {
						fontFamily: 'sans-serif',
						fontWeight: 'bold',
						color: function() {
							const colors = [
								'#00ffff', '#409eff', '#67c23a', 
								'#e6a23c', '#f56c6c', '#909399',
								'#00d4ff', '#48c0a8', '#ff6b9d'
							]
							return colors[Math.floor(Math.random() * colors.length)]
						}
					},
					emphasis: {
						focus: 'self',
						textStyle: {
							shadowBlur: 10,
							shadowColor: '#00ffff'
						}
					},
					data: wordCloudData
				}]
			}
			this.charts.brand.setOption(option)
		},
		updateTempTrendChart() {
			const data = this.climateData.slice(0, 30)
			const times = data.map((item, index) => {
				if (item.dangdishijian) {
					const date = new Date(item.dangdishijian)
					return `${date.getMonth() + 1}/${date.getDate()} ${date.getHours()}:${String(date.getMinutes()).padStart(2, '0')}`
				}
				return `数据${index + 1}`
			})
		
			const option = {
				tooltip: { trigger: 'axis' },
				legend: {
					data: ['地面温度', '露点温度'],
					top: 5,
					textStyle: { color: '#8ab4f8', fontSize: 10 }
				},
				grid: { top: 35, right: 20, bottom: 30, left: 50 },
				xAxis: {
					type: 'category',
					data: times,
					axisLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.3)' } },
					axisLabel: { 
						color: '#8ab4f8', 
						fontSize: 9,
						rotate: 45
					}
				},
				yAxis: {
					type: 'value',
					name: '温度(℃)',
					splitLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.2)' } },
					axisLabel: { color: '#8ab4f8', fontSize: 10 },
					nameTextStyle: { color: '#8ab4f8', fontSize: 10 }
				},
				series: [
					{
						name: '地面温度',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.dimianwendu) || 0),
						itemStyle: { color: '#f56c6c' },
						lineStyle: { width: 2 },
						areaStyle: {
							color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
								{ offset: 0, color: 'rgba(245, 108, 108, 0.4)' },
								{ offset: 1, color: 'rgba(245, 108, 108, 0.05)' }
							])
						}
					},
					{
						name: '露点温度',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.ludianwendu) || 0),
						itemStyle: { color: '#e6a23c' },
						lineStyle: { width: 2, type: 'dashed' }
					}
				]
			}
			this.charts.tempTrend.setOption(option)
		},
		updatePressureTrendChart() {
			const data = this.climateData.slice(0, 30)
			const times = data.map((item, index) => {
				if (item.dangdishijian) {
					const date = new Date(item.dangdishijian)
					return `${date.getMonth() + 1}/${date.getDate()} ${date.getHours()}:${String(date.getMinutes()).padStart(2, '0')}`
				}
				return `数据${index + 1}`
			})
		
			const option = {
				tooltip: { trigger: 'axis' },
				legend: {
					data: ['气象站气压', '海平面气压'],
					top: 5,
					textStyle: { color: '#8ab4f8', fontSize: 10 }
				},
				grid: { top: 35, right: 20, bottom: 30, left: 50 },
				xAxis: {
					type: 'category',
					data: times,
					axisLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.3)' } },
					axisLabel: { 
						color: '#8ab4f8', 
						fontSize: 9,
						rotate: 45
					}
				},
				yAxis: {
					type: 'value',
					name: '气压(hPa)',
					splitLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.2)' } },
					axisLabel: { color: '#8ab4f8', fontSize: 10 },
					nameTextStyle: { color: '#8ab4f8', fontSize: 10 }
				},
				series: [
					{
						name: '气象站气压',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.qixiangzhandaqiya) || 0),
						itemStyle: { color: '#409eff' },
						lineStyle: { width: 2 },
						areaStyle: {
							color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
								{ offset: 0, color: 'rgba(64, 158, 255, 0.4)' },
								{ offset: 1, color: 'rgba(64, 158, 255, 0.05)' }
							])
						}
					},
					{
						name: '海平面气压',
						type: 'line',
						smooth: true,
						data: data.map(item => parseFloat(item.haipingmiandaqiya) || 0),
						itemStyle: { color: '#67c23a' },
						lineStyle: { width: 2, type: 'dashed' }
					}
				]
			}
			this.charts.pressureTrend.setOption(option)
		},
		updateCloudChart() {
			const cloudMap = {}
			const visibilityMap = { '<1km': 0, '1-5km': 0, '5-10km': 0, '>10km': 0 }
				
			this.climateData.forEach(item => {
				const cloud = item.zongyunliang || '未知'
				cloudMap[cloud] = (cloudMap[cloud] || 0) + 1
					
				const visibility = parseFloat(item.nengjiandu) || 10
				if (visibility < 1) visibilityMap['<1km']++
				else if (visibility < 5) visibilityMap['1-5km']++
				else if (visibility < 10) visibilityMap['5-10km']++
				else visibilityMap['>10km']++
			})
		
			const option = {
				tooltip: { trigger: 'axis' },
				legend: {
					data: ['云量', '能见度'],
					top: 10,
					textStyle: { color: '#8ab4f8', fontSize: 10 }
				},
				grid: { top: 40, right: 20, bottom: 30, left: 50 },
				xAxis: {
					type: 'category',
					data: Object.keys(cloudMap),
					axisLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.3)' } },
					axisLabel: { color: '#8ab4f8', fontSize: 10 }
				},
				yAxis: [
					{
						type: 'value',
						name: '云量',
						splitLine: { lineStyle: { color: 'rgba(0, 200, 255, 0.2)' } },
						axisLabel: { color: '#8ab4f8', fontSize: 10 },
						nameTextStyle: { color: '#8ab4f8', fontSize: 10 }
					},
					{
						type: 'value',
						name: '能见度',
						splitLine: { show: false },
						axisLabel: { color: '#8ab4f8', fontSize: 10 },
						nameTextStyle: { color: '#8ab4f8', fontSize: 10 }
					}
				],
				series: [
					{
						name: '云量',
						type: 'bar',
						data: Object.values(cloudMap),
						itemStyle: {
							color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
								{ offset: 0, color: '#00ffff' },
								{ offset: 1, color: '#409eff' }
							])
						}
					},
					{
						name: '能见度',
						type: 'line',
						yAxisIndex: 1,
						data: Object.values(visibilityMap),
						itemStyle: { color: '#e6a23c' },
						smooth: true
					}
				]
			}
			this.charts.cloud.setOption(option)
		},
		handleResize() {
			Object.values(this.charts).forEach(chart => chart.resize())
		}
	}
}
</script>

<style scoped>
.dashboard-container {
	min-height: 100vh;
	background: radial-gradient(ellipse at center, #0d2137 0%, #091420 70%, #050a10 100%);
	padding: 15px;
	color: #fff;
	position: relative;
	overflow: hidden;
	height: 100vh;
	display: flex;
	flex-direction: column;
}

.dashboard-container::before {
	content: '';
	position: absolute;
	top: 0;
	left: 0;
	right: 0;
	bottom: 0;
	background-image: 
		linear-gradient(rgba(0, 150, 255, 0.05) 1px, transparent 1px),
		linear-gradient(90deg, rgba(0, 150, 255, 0.05) 1px, transparent 1px);
	background-size: 40px 40px;
	pointer-events: none;
	z-index: 0;
}

.bg-decoration {
	position: fixed;
	top: 0;
	left: 0;
	width: 100%;
	height: 100%;
	pointer-events: none;
	z-index: 0;
}

.corner-decoration {
	position: absolute;
	width: 150px;
	height: 150px;
	border: 3px solid rgba(0, 200, 255, 0.3);
}

.corner-decoration.top-left {
	top: 10px;
	left: 10px;
	border-right: none;
	border-bottom: none;
}

.corner-decoration.top-right {
	top: 10px;
	right: 10px;
	border-left: none;
	border-bottom: none;
}

.corner-decoration.bottom-left {
	bottom: 10px;
	left: 10px;
	border-right: none;
	border-top: none;
}

.corner-decoration.bottom-right {
	bottom: 10px;
	right: 10px;
	border-left: none;
	border-top: none;
}

.header {
	position: relative;
	z-index: 10;
	display: flex;
	align-items: center;
	justify-content: center;
	padding: 10px 20px;
	margin-bottom: 10px;
	background: linear-gradient(90deg, 
		rgba(0, 100, 200, 0.1) 0%, 
		rgba(0, 150, 255, 0.2) 50%, 
		rgba(0, 100, 200, 0.1) 100%);
	border: 1px solid rgba(0, 200, 255, 0.4);
	border-radius: 4px;
	box-shadow: 0 0 30px rgba(0, 150, 255, 0.3), inset 0 0 20px rgba(0, 150, 255, 0.1);
	flex-shrink: 0;
}

.header-line {
	flex: 1;
	height: 2px;
	background: linear-gradient(90deg, 
		transparent 0%, 
		rgba(0, 200, 255, 0.6) 20%, 
		rgba(0, 255, 255, 1) 50%, 
		rgba(0, 200, 255, 0.6) 80%, 
		transparent 100%);
	box-shadow: 0 0 10px rgba(0, 200, 255, 0.8);
}

.title {
	margin: 0 20px;
	font-size: clamp(18px, 2.5vw, 28px);
	font-weight: bold;
	color: #00ffff;
	text-shadow: 0 0 20px rgba(0, 255, 255, 0.8), 0 0 40px rgba(0, 200, 255, 0.5);
	letter-spacing: 4px;
	white-space: nowrap;
}

.time-display {
	position: absolute;
	right: 20px;
	font-size: clamp(12px, 1.5vw, 16px);
	color: #00d4ff;
	text-shadow: 0 0 10px rgba(0, 200, 255, 0.5);
}

.main-content {
	position: relative;
	z-index: 10;
	display: grid;
	grid-template-columns: 1fr 1.5fr 1fr;
	gap: 10px;
	flex: 1;
	min-height: 0;
	overflow: hidden;
}

.left-column,
.right-column {
	display: flex;
	flex-direction: column;
	gap: 10px;
	overflow-y: auto;
	overflow-x: hidden;
}

.center-column {
	display: flex;
	flex-direction: column;
	gap: 10px;
	overflow-y: auto;
	overflow-x: hidden;
}

.panel {
	position: relative;
	background: rgba(0, 30, 60, 0.4);
	border: 1px solid rgba(0, 200, 255, 0.3);
	border-radius: 4px;
	padding: 10px;
	box-shadow: 0 0 15px rgba(0, 150, 255, 0.2), inset 0 0 15px rgba(0, 150, 255, 0.05);
	flex-shrink: 0;
}

.panel::before {
	content: '';
	position: absolute;
	top: 0;
	left: 0;
	right: 0;
	height: 2px;
	background: linear-gradient(90deg, 
		transparent 0%, 
		rgba(0, 255, 255, 0.8) 50%, 
		transparent 100%);
	box-shadow: 0 0 10px rgba(0, 255, 255, 0.8);
}

.panel-title {
	display: flex;
	align-items: center;
	gap: 8px;
	margin-bottom: 10px;
	padding-bottom: 8px;
	border-bottom: 1px solid rgba(0, 200, 255, 0.2);
}

.title-bar {
	width: 4px;
	height: 18px;
	background: linear-gradient(180deg, #00ffff, #0080ff);
	box-shadow: 0 0 10px rgba(0, 255, 255, 0.8);
}

.panel-title span:last-child {
	font-size: clamp(13px, 1.5vw, 16px);
	font-weight: bold;
	color: #00d4ff;
	text-shadow: 0 0 10px rgba(0, 200, 255, 0.5);
}

.kpi-grid {
	display: grid;
	grid-template-columns: repeat(2, 1fr);
	gap: 8px;
}

.kpi-item {
	background: rgba(0, 50, 100, 0.3);
	border: 1px solid rgba(0, 200, 255, 0.2);
	border-radius: 4px;
	padding: 8px;
	text-align: center;
}

.kpi-label {
	font-size: clamp(10px, 1.2vw, 12px);
	color: #8ab4f8;
	margin-bottom: 5px;
}

.kpi-value {
	font-size: clamp(20px, 2.5vw, 28px);
	font-weight: bold;
	color: #00ffff;
	text-shadow: 0 0 15px rgba(0, 255, 255, 0.6);
}

.chart-single {
	background: rgba(0, 30, 60, 0.3);
	border: 1px solid rgba(0, 200, 255, 0.15);
	border-radius: 4px;
	padding: 8px;
	margin-bottom: 8px;
}

.chart-title {
	font-size: clamp(11px, 1.2vw, 13px);
	color: #8ab4f8;
	margin-bottom: 8px;
	text-align: center;
}

.chart-medium {
	width: 100%;
	height: clamp(180px, 20vh, 220px);
}

.chart-small {
	width: 100%;
	height: clamp(120px, 14vh, 140px);
}

.panel-main {
	min-height: clamp(250px, 30vh, 350px);
	max-height: clamp(250px, 35vh, 400px);
}

.chart-main {
	width: 100%;
	height: clamp(220px, 26vh, 260px);
}

.center-grid {
	display: grid;
	grid-template-columns: repeat(2, 1fr);
	gap: 10px;
}

.panel-center-item {
	position: relative;
	background: rgba(0, 30, 60, 0.4);
	border: 1px solid rgba(0, 200, 255, 0.3);
	border-radius: 4px;
	padding: 10px;
	box-shadow: 0 0 15px rgba(0, 150, 255, 0.2), inset 0 0 15px rgba(0, 150, 255, 0.05);
}

.panel-center-item::before {
	content: '';
	position: absolute;
	top: 0;
	left: 0;
	right: 0;
	height: 2px;
	background: linear-gradient(90deg, 
		transparent 0%, 
		rgba(0, 255, 255, 0.8) 50%, 
		transparent 100%);
	box-shadow: 0 0 10px rgba(0, 255, 255, 0.8);
}

.chart-center {
	width: 100%;
	height: clamp(150px, 18vh, 180px);
}
/* 响应式布局 */
@media (max-width: 1400px) {
	.main-content {
		grid-template-columns: 1fr 1.3fr 1fr;
	}
}

@media (max-width: 1200px) {
	.main-content {
		grid-template-columns: 1fr 1fr;
		gap: 8px;
	}
	
	.center-column {
		grid-column: 1 / -1;
		order: -1;
	}
	
	.center-grid {
		grid-template-columns: repeat(2, 1fr);
	}
}

@media (max-width: 768px) {
	.dashboard-container {
		padding: 8px;
	}
	
	.main-content {
		grid-template-columns: 1fr;
		gap: 8px;
	}
	
	.left-column,
	.right-column,
	.center-column {
		grid-column: 1;
	}
	
	.center-column {
		order: -1;
	}
	
	.center-grid {
		grid-template-columns: 1fr;
	}
	
	.kpi-grid {
		grid-template-columns: repeat(2, 1fr);
	}
}
</style>
