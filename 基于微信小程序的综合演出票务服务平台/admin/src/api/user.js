/* 管理员用户管理接口 */
import request from '@/utils/request'

/* 获取用户分页列表 */
export function getUserList(params) {
  return request({ url: '/sysUser/page', method: 'get', params })
}

/* 新增用户 */
export function addUser(data) {
  return request({ url: '/sysUser/add', method: 'post', data })
}

/* 更新用户 */
export function updateUser(data) {
  return request({ url: '/sysUser/update', method: 'put', data })
}

/* 删除用户 */
export function deleteUser(id) {
  return request({ url: `/sysUser/delete/${id}`, method: 'delete' })
}

/* 重置密码 */
export function resetPassword(data) {
  return request({ url: '/sysUser/changePassword', method: 'put', data })
}
