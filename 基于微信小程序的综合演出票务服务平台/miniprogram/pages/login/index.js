/**
 * 登录页面 - 账号密码登录
 */
const { post, fullImageUrl } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    statusBarHeight: 20,
    username: '',
    password: '',
    canLogin: false,
    wxLoginLoading: false
  },

  onLoad() {
    const sysInfo = wx.getSystemInfoSync()
    this.setData({ statusBarHeight: sysInfo.statusBarHeight || 20 })
  },

  goBack() {
    wx.navigateBack({ fail: () => wx.switchTab({ url: '/pages/index/index' }) })
  },

  goRegister() {
    wx.navigateTo({ url: '/pages/register/index' })
  },

  onUsernameInput(e) {
    this.setData({ username: e.detail.value })
    this.checkCanLogin()
  },

  onPasswordInput(e) {
    this.setData({ password: e.detail.value })
    this.checkCanLogin()
  },

  checkCanLogin() {
    const canLogin = this.data.username.length >= 3 && this.data.password.length >= 3
    this.setData({ canLogin })
  },

  async doLogin() {
    if (!this.data.canLogin) return
    const { username, password } = this.data

    try {
      const res = await post('/wxUser/login', { username, password })
      this.handleLoginSuccess(res.data)
    } catch (e) {
      // request工具已处理错误提示
    }
  },

  async doWxLogin() {
    if (this.data.wxLoginLoading) return

    this.setData({ wxLoginLoading: true })
    try {
      const code = await this.getWxLoginCode()
      const res = await post('/wxUser/miniLogin', {
        code,
        nickname: '',
        avatar: ''
      })
      this.handleLoginSuccess(res.data)
    } catch (e) {
      if (e && e.errMsg && e.errMsg.indexOf('login') !== -1) {
        wx.showToast({ title: '微信登录失败，请重试', icon: 'none' })
      }
    } finally {
      this.setData({ wxLoginLoading: false })
    }
  },

  getWxLoginCode() {
    return new Promise((resolve, reject) => {
      wx.login({
        success: (res) => {
          if (res.code) {
            resolve(res.code)
            return
          }
          wx.showToast({ title: '微信登录失败，请重试', icon: 'none' })
          reject(res)
        },
        fail: (err) => {
          wx.showToast({ title: '微信登录失败，请重试', icon: 'none' })
          reject(err)
        }
      })
    })
  },

  handleLoginSuccess(data) {
    const token = data.token
    const userInfo = data
    if (userInfo.avatar) {
      userInfo.avatar = fullImageUrl(userInfo.avatar)
    }
    auth.setToken(token)
    auth.setUserInfo(userInfo)
    const app = getApp()
    app.setLoginInfo(token, userInfo)

    wx.showToast({ title: '登录成功', icon: 'success' })
    setTimeout(() => {
      wx.switchTab({ url: '/pages/index/index' })
    }, 1500)
  }
})
