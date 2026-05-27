/* 用户状态管理 - Pinia Store */
import { defineStore } from 'pinia'
import { getToken, setToken, removeToken } from '@/utils/auth'
import { login as loginApi, getUserInfo } from '@/api/auth'
import { getMenuTree, getRoleMenus } from '@/api/menu'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: getToken() || '',
    userInfo: JSON.parse(localStorage.getItem('userInfo') || '{}'),
    menus: [],
    roles: []
  }),

  getters: {
    /* 获取用户头像 */
    avatar: (state) => state.userInfo.avatar || '',
    /* 获取用户名 */
    username: (state) => state.userInfo.username || '',
    /* 是否已登录 */
    isLoggedIn: (state) => !!state.token
  },

  actions: {
    /* 登录 */
    async login(loginForm) {
      const res = await loginApi(loginForm)
      const data = res.data || res
      const token = data.token || data
      this.token = token
      setToken(token)
      if (typeof data === 'object') {
        this.userInfo = data
        localStorage.setItem('userInfo', JSON.stringify(data))
      }
      return res
    },

    /* 获取用户信息 */
    async fetchUserInfo() {
      const id = this.userInfo?.id
      if (!id) return this.userInfo
      const res = await getUserInfo(id)
      this.userInfo = res.data || res
      localStorage.setItem('userInfo', JSON.stringify(this.userInfo))
      return res
    },

    /* 获取菜单树（根据角色动态获取） */
    async fetchMenus() {
      const roleId = this.userInfo?.roleId
      let res
      if (roleId) {
        res = await getRoleMenus(roleId)
      } else {
        res = await getMenuTree()
      }
      this.menus = res.data || []
      return this.menus
    },

    /* 更新用户信息（局部更新，如头像） */
    updateUserInfo(info) {
      this.userInfo = { ...this.userInfo, ...info }
      localStorage.setItem('userInfo', JSON.stringify(this.userInfo))
    },

    /* 退出登录 */
    logout() {
      this.token = ''
      this.userInfo = {}
      this.menus = []
      this.roles = []
      removeToken()
      localStorage.removeItem('userInfo')
    }
  }
})
