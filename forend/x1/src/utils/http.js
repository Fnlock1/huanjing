import axios from 'axios'
import config from '@/config/config'
import router from '@/router'

const http = axios.create({
  baseURL: config.baseUrl,
  timeout: 10000
})

// 请求拦截器
http.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('frontToken')
    if (token) {
      config.headers['Token'] = token
    }
    return config
  },
  (error) => Promise.reject(error)
)

// 响应拦截器
http.interceptors.response.use(
  (response) => {
    if (response.data.code === 401 || response.data.code === 403) {
      localStorage.clear()
      router.push('/login')
    }
    return response.data
  },
  (error) => Promise.reject(error)
)

export default http
