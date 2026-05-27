/* 场次管理接口 */
import request from '@/utils/request'

/* 获取场次分页列表 */
export function getSessionList(params) {
  return request({ url: '/activitySession/page', method: 'get', params })
}

/* 根据活动获取场次列表 */
export function getSessionsByActivity(activityId) {
  return request({ url: `/activitySession/list/${activityId}`, method: 'get' })
}

/* 新增场次 */
export function addSession(data) {
  return request({ url: '/activitySession/add', method: 'post', data })
}

/* 更新场次 */
export function updateSession(data) {
  return request({ url: '/activitySession/update', method: 'put', data })
}

/* 删除场次 */
export function deleteSession(id) {
  return request({ url: `/activitySession/delete/${id}`, method: 'delete' })
}
