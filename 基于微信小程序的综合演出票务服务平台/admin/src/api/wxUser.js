/* 微信用户管理接口 */
import request from '@/utils/request'

/* 获取微信用户分页列表 */
export function getWxUserList(params) {
  return request({ url: '/wxUser/page', method: 'get', params })
}

/* 获取微信用户详情 */
export function getWxUserDetail(id) {
  return request({ url: `/wxUser/detail/${id}`, method: 'get' })
}

/* 切换微信用户状态（启用/禁用） */
export function toggleWxUserStatus(id) {
  return request({ url: `/wxUser/toggleStatus/${id}`, method: 'put' })
}
