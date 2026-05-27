/* 活动分类管理接口 */
import request from '@/utils/request'

/* 获取分类分页列表 */
export function getCategoryList(params) {
  return request({ url: '/activityCategory/page', method: 'get', params })
}

/* 获取全部分类列表 */
export function getAllCategories() {
  return request({ url: '/activityCategory/list', method: 'get' })
}

/* 新增分类 */
export function addCategory(data) {
  return request({ url: '/activityCategory/add', method: 'post', data })
}

/* 更新分类 */
export function updateCategory(data) {
  return request({ url: '/activityCategory/update', method: 'put', data })
}

/* 删除分类 */
export function deleteCategory(id) {
  return request({ url: `/activityCategory/delete/${id}`, method: 'delete' })
}
