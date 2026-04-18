import { createApp } from 'vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import zhCn from 'element-plus/dist/locale/zh-cn.mjs'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'
import config from './config/config'
import * as utils from './utils/system'
import http from './utils/http'
import validate from './common/validate'

const app = createApp(App)
const pinia = createPinia()

// 注册所有图标
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

app.use(pinia)
app.use(router)
app.use(ElementPlus, { locale: zhCn })

// 全局属性
app.config.globalProperties.$config = config
app.config.globalProperties.$utils = utils
app.config.globalProperties.$http = http
app.config.globalProperties.$validate = validate
app.config.globalProperties.isAuth = utils.isAuth
app.config.globalProperties.isBackAuth = utils.isBackAuth
app.config.globalProperties.getCurDateTime = utils.getCurDateTime
app.config.globalProperties.getCurDate = utils.getCurDate

app.mount('#app')
