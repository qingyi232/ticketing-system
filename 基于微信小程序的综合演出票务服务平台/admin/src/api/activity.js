/* 活动管理接口 */
import request from '@/utils/request'

/* 获取活动分页列表 */
export function getActivityList(params) {
  return request({ url: '/activity/page', method: 'get', params })
}

/* 获取全部活动列表 */
export function getAllActivities() {
  return request({ url: '/activity/list', method: 'get' })
}

/* 获取活动详情 */
export function getActivityDetail(id) {
  return request({ url: `/activity/detail/${id}`, method: 'get' })
}

/* 新增活动 */
export function addActivity(data) {
  return request({ url: '/activity/add', method: 'post', data })
}

/* 更新活动 */
export function updateActivity(data) {
  return request({ url: '/activity/update', method: 'put', data })
}

/* 删除活动 */
export function deleteActivity(id) {
  return request({ url: `/activity/delete/${id}`, method: 'delete' })
}

/* 修改活动状态 */
export function changeStatus(id, status) {
  return request({ url: `/activity/changeStatus/${id}/${status}`, method: 'put' })
}
