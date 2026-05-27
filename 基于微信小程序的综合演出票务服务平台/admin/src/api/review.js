/* 评价管理接口 */
import request from '@/utils/request'

/* 获取评价分页列表 */
export function getReviewList(params) {
  return request({ url: '/review/page', method: 'get', params })
}

/* 切换评价显示状态 */
export function toggleReviewStatus(id) {
  return request({ url: `/review/toggleStatus/${id}`, method: 'put' })
}

/* 删除评价 */
export function deleteReview(id) {
  return request({ url: `/review/delete/${id}`, method: 'delete' })
}
