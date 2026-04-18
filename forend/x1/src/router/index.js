import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/index/home' },
  {
    path: '/index',
    component: () => import('@/pages/index.vue'),
    children: [
      { path: 'home', component: () => import('@/pages/home/home.vue') },
      { path: 'center', component: () => import('@/pages/center/center.vue') },
      { path: 'storeup', component: () => import('@/pages/storeup/list.vue') },
      { path: 'news', component: () => import('@/pages/news/news-list.vue') },
      { path: 'newsDetail', component: () => import('@/pages/news/news-detail.vue') },
      { path: 'yonghu', component: () => import('@/pages/yonghu/list.vue') },
      { path: 'yonghuDetail', component: () => import('@/pages/yonghu/detail.vue') },
      { path: 'yonghuAdd', component: () => import('@/pages/yonghu/add.vue') },
      { path: 'qihoushuju', component: () => import('@/pages/qihoushuju/list.vue') },
      { path: 'qihoushujuDetail', component: () => import('@/pages/qihoushuju/detail.vue') },
      { path: 'qihoushujuAdd', component: () => import('@/pages/qihoushuju/add.vue') },
      // 土壤信息路由
      { path: 'soilList', component: () => import('@/pages/soil/list.vue') },
      { path: 'soilDetail', component: () => import('@/pages/soil/detail.vue') },
      { path: 'soilAdd', component: () => import('@/pages/soil/add.vue') },
      // 种子信息路由
      { path: 'seedList', component: () => import('@/pages/seed/list.vue') },
      { path: 'seedDetail', component: () => import('@/pages/seed/detail.vue') },
      { path: 'seedAdd', component: () => import('@/pages/seed/add.vue') },
      { path: 'newstype', component: () => import('@/pages/newstype/list.vue') },
      { path: 'newstypeDetail', component: () => import('@/pages/newstype/detail.vue') },
      { path: 'newstypeAdd', component: () => import('@/pages/newstype/add.vue') }
    ]
  },
  { path: '/login', component: () => import('@/pages/login/login.vue') },
  { path: '/register', component: () => import('@/pages/register/register.vue') },
  { path: '/pay', component: () => import('@/pages/pay.vue') },
  { path: '/dashboard', component: () => import('@/pages/dashboard/dashboard.vue') },
  // 后台管理路由
  {
    path: '/admin',
    component: () => import('@/pages/admin/index.vue'),
    redirect: '/admin/home',
    children: [
      { path: 'home', component: () => import('@/pages/admin/home.vue') },
      { path: 'adminList', component: () => import('@/pages/admin/admin_list.vue') },
      { path: 'yonghuList', component: () => import('@/pages/admin/yonghu_list.vue') },
      { path: 'qihoushujuList', component: () => import('@/pages/admin/qihoushuju_list.vue') },
      { path: 'soilList', component: () => import('@/pages/admin/soil_list.vue') },
      { path: 'seedList', component: () => import('@/pages/admin/seed_list.vue') },
      { path: 'newsList', component: () => import('@/pages/admin/news_list.vue') },
      { path: 'newstypeList', component: () => import('@/pages/admin/newstype_list.vue') }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

export default router
