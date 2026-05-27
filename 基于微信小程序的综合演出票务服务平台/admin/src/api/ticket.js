/* 票种管理接口 */
import request from '@/utils/request'

/* 获取票种分页列表 */
export function getTicketTypeList(params) {
  return request({ url: '/ticketType/page', method: 'get', params })
}

/* 根据场次获取票种列表 */
export function getTicketsBySession(sessionId) {
  return request({ url: `/ticketType/list/${sessionId}`, method: 'get' })
}

/* 新增票种 */
export function addTicketType(data) {
  return request({ url: '/ticketType/add', method: 'post', data })
}

/* 更新票种 */
export function updateTicketType(data) {
  return request({ url: '/ticketType/update', method: 'put', data })
}

/* 删除票种 */
export function deleteTicketType(id) {
  return request({ url: `/ticketType/delete/${id}`, method: 'delete' })
}
