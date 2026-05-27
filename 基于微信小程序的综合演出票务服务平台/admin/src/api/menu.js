/* 菜单管理接口 */
import request from '@/utils/request'

/* 获取菜单树 */
export function getMenuTree() {
  return request({ url: '/sysMenu/tree', method: 'get' })
}

/* 获取菜单列表 */
export function getMenuList(params) {
  return request({ url: '/sysMenu/list', method: 'get', params })
}

/* 新增菜单 */
export function addMenu(data) {
  return request({ url: '/sysMenu/add', method: 'post', data })
}

/* 更新菜单 */
export function updateMenu(data) {
  return request({ url: '/sysMenu/update', method: 'put', data })
}

/* 删除菜单 */
export function deleteMenu(id) {
  return request({ url: `/sysMenu/delete/${id}`, method: 'delete' })
}

/* 获取角色菜单树 */
export function getRoleMenus(roleId) {
  return request({ url: `/sysMenu/tree/${roleId}`, method: 'get' })
}
