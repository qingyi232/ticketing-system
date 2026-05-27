/* 认证相关接口 */
import request from '@/utils/request'

/* 管理员登录 */
export function login(data) {
  return request({ url: '/sysUser/login', method: 'post', data })
}

/* 管理员注册 */
export function register(data) {
  return request({ url: '/sysUser/register', method: 'post', data })
}

/* 获取当前用户信息 */
export function getUserInfo(id) {
  return request({ url: `/sysUser/detail/${id}`, method: 'get' })
}

/* 更新个人资料 */
export function updateProfile(data) {
  return request({ url: '/sysUser/update', method: 'put', data })
}

/* 修改密码 */
export function updatePassword(data) {
  return request({ url: '/sysUser/changePassword', method: 'put', data })
}

/* 上传头像 */
export function uploadAvatar(data) {
  return request({ url: '/sysUser/updateAvatar', method: 'put', data })
}
