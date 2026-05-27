/* 意见反馈管理接口 */
import request from '@/utils/request'

/* 获取反馈分页列表 */
export function getFeedbackList(params) {
  return request({ url: '/feedback/page', method: 'get', params })
}

/* 回复反馈 */
export function replyFeedback(data) {
  return request({ url: '/feedback/reply', method: 'put', data })
}

/* 删除反馈 */
export function deleteFeedback(id) {
  return request({ url: `/feedback/delete/${id}`, method: 'delete' })
}
