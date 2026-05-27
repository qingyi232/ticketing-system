/* Axios 请求封装 - 统一处理请求拦截、响应拦截、错误处理 */
import axios from 'axios'
import { ElMessage } from 'element-plus'
import { getToken, removeToken } from './auth'
import router from '../router'

/* 创建 axios 实例 */
const service = axios.create({
  baseURL: '/api',
  timeout: 15000
})

/* 请求拦截器 - 自动携带 token */
service.interceptors.request.use(
  config => {
    const token = getToken()
    if (token) {
      config.headers['token'] = token
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

/* 响应拦截器 - 统一处理响应数据和错误 */
service.interceptors.response.use(
  response => {
    const res = response.data
    /* 如果返回的不是成功状态码，弹出错误提示 */
    if (res.code !== 0 && res.code !== 200) {
      ElMessage.error(res.msg || res.message || '请求失败')
      /* 401 表示未授权，跳转登录页 */
      if (res.code === 401) {
        removeToken()
        router.push('/login')
      }
      return Promise.reject(new Error(res.msg || res.message || '请求失败'))
    }
    return res
  },
  error => {
    /* HTTP 状态码错误处理 */
    if (error.response) {
      const status = error.response.status
      if (status === 401) {
        ElMessage.error('登录已过期，请重新登录')
        removeToken()
        router.push('/login')
      } else if (status === 403) {
        ElMessage.error('没有权限访问')
      } else if (status === 404) {
        ElMessage.error('请求的资源不存在')
      } else if (status === 500) {
        ElMessage.error('服务器内部错误')
      } else {
        ElMessage.error(error.message || '网络错误')
      }
    } else {
      ElMessage.error('网络连接失败，请检查网络')
    }
    return Promise.reject(error)
  }
)

export default service
