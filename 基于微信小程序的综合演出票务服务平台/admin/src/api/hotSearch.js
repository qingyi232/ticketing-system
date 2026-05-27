/* 热门搜索管理接口 */
import request from '@/utils/request'

/* 获取热门搜索分页列表 */
export function getHotSearchList(params) {
  return request({ url: '/hotSearch/page', method: 'get', params })
}

/* 获取全部热门搜索列表 */
export function getAllHotSearches() {
  return request({ url: '/hotSearch/list', method: 'get' })
}

/* 新增热门搜索 */
export function addHotSearch(data) {
  return request({ url: '/hotSearch/add', method: 'post', data })
}

/* 更新热门搜索 */
export function updateHotSearch(data) {
  return request({ url: '/hotSearch/update', method: 'put', data })
}

/* 删除热门搜索 */
export function deleteHotSearch(id) {
  return request({ url: `/hotSearch/delete/${id}`, method: 'delete' })
}
