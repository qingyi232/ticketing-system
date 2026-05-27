/* 场馆管理接口 */
import request from '@/utils/request'

/* 获取场馆分页列表 */
export function getVenueList(params) {
  return request({ url: '/venue/page', method: 'get', params })
}

/* 获取全部场馆列表 */
export function getAllVenues() {
  return request({ url: '/venue/list', method: 'get' })
}

/* 新增场馆 */
export function addVenue(data) {
  return request({ url: '/venue/add', method: 'post', data })
}

/* 更新场馆 */
export function updateVenue(data) {
  return request({ url: '/venue/update', method: 'put', data })
}

/* 删除场馆 */
export function deleteVenue(id) {
  return request({ url: `/venue/delete/${id}`, method: 'delete' })
}
