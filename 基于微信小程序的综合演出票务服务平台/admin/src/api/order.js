/* 订单管理接口 */
import request from '@/utils/request'

/* 获取订单分页列表 */
export function getOrderList(params) {
  return request({ url: '/ticketOrder/page', method: 'get', params })
}

/* 获取订单详情 */
export function getOrderDetail(id) {
  return request({ url: `/ticketOrder/detail/${id}`, method: 'get' })
}

/* 核销订单 */
export function verifyOrder(id) {
  return request({ url: `/ticketOrder/verify/${id}`, method: 'put' })
}

/* 审批通过退款 */
export function approveRefund(id) {
  return request({ url: `/ticketOrder/approveRefund/${id}`, method: 'put' })
}

/* 驳回退款申请 */
export function rejectRefund(id) {
  return request({ url: `/ticketOrder/rejectRefund/${id}`, method: 'put' })
}

/* 通过核验码核销订单 */
export function verifyByCode(code) {
  return request({ url: `/ticketOrder/verifyByCode/${code}`, method: 'put' })
}
