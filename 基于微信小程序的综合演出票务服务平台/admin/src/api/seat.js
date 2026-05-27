/* 座位管理接口 */
import request from '@/utils/request'

/* 获取座位分页列表 */
export function getSeatList(params) {
  return request({ url: '/seat/page', method: 'get', params })
}

/* 根据场次获取座位列表 */
export function getSeatsBySession(sessionId) {
  return request({ url: `/seat/list/${sessionId}`, method: 'get' })
}

/* 批量生成座位 */
export function batchAddSeats(data) {
  return request({ url: '/seat/batchAdd', method: 'post', data })
}

/* 新增座位 */
export function addSeat(data) {
  return request({ url: '/seat/add', method: 'post', data })
}

/* 更新座位 */
export function updateSeat(data) {
  return request({ url: '/seat/update', method: 'put', data })
}

/* 删除座位 */
export function deleteSeat(id) {
  return request({ url: `/seat/delete/${id}`, method: 'delete' })
}

/* 删除场次下所有座位 */
export function deleteSeatsBySession(sessionId) {
  return request({ url: `/seat/deleteBySession/${sessionId}`, method: 'delete' })
}
