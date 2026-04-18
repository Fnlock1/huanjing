export default {
  baseUrl: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/',
  imgBase:  'http://localhost:8000/',
  name: '/api',
  indexNav: [
    { name: '气候数据', url: '/index/qihoushuju' },
    { name: '土壤信息', url: '/index/soilList' },
    { name: '种子信息', url: '/index/seedList' },
    { name: '公告信息', url: '/index/news' },
    { name: '可视化大屏', url: '/dashboard' }
  ]
}
