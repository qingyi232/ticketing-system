/* 轮播图管理接口 */
import request from '@/utils/request'

/* 获取轮播图分页列表 */
export function getBannerList(params) {
  return request({ url: '/banner/page', method: 'get', params })
}

/* 获取全部轮播图列表 */
export function getAllBanners() {
  return request({ url: '/banner/list', method: 'get' })
}

/* 新增轮播图 */
export function addBanner(data) {
  return request({ url: '/banner/add', method: 'post', data })
}

/* 更新轮播图 */
export function updateBanner(data) {
  return request({ url: '/banner/update', method: 'put', data })
}

/* 删除轮播图 */
export function deleteBanner(id) {
  return request({ url: `/banner/delete/${id}`, method: 'delete' })
}
