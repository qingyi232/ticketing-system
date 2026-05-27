/* 角色管理接口 */
import request from '@/utils/request'

/* 获取角色分页列表 */
export function getRoleList(params) {
  return request({ url: '/sysRole/page', method: 'get', params })
}

/* 获取全部角色列表 */
export function getAllRoles() {
  return request({ url: '/sysRole/list', method: 'get' })
}

/* 新增角色 */
export function addRole(data) {
  return request({ url: '/sysRole/add', method: 'post', data })
}

/* 更新角色 */
export function updateRole(data) {
  return request({ url: '/sysRole/update', method: 'put', data })
}

/* 删除角色 */
export function deleteRole(id) {
  return request({ url: `/sysRole/delete/${id}`, method: 'delete' })
}

/* 分配菜单权限 */
export function assignMenus(data) {
  return request({ url: '/sysRole/assignMenus', method: 'post', data })
}

/* 获取角色已分配的菜单ID列表 */
export function getRoleMenuIds(roleId) {
  return request({ url: `/sysRole/menuIds/${roleId}`, method: 'get' })
}
