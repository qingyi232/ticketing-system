/**
 * 注册页面 - 账号密码注册
 */
const { post, fullImageUrl } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    statusBarHeight: 20,
    username: '',
    nickname: '',
    phone: '',
    password: '',
    confirmPassword: '',
    canRegister: false
  },

  onLoad() {
    const sysInfo = wx.getSystemInfoSync()
    this.setData({ statusBarHeight: sysInfo.statusBarHeight || 20 })
  },

  goBack() {
    wx.navigateBack()
  },

  goLogin() {
    wx.navigateBack()
  },

  onInput(e) {
    const field = e.currentTarget.dataset.field
    this.setData({ [field]: e.detail.value })
    this.checkCanRegister()
  },

  checkCanRegister() {
    const { username, password, confirmPassword } = this.data
    const canRegister = username.length >= 3 && password.length >= 3 && confirmPassword.length >= 3
    this.setData({ canRegister })
  },

  async doRegister() {
    if (!this.data.canRegister) return
    const { username, nickname, phone, password, confirmPassword } = this.data

    if (password !== confirmPassword) {
      wx.showToast({ title: '两次密码不一致', icon: 'none' })
      return
    }

    if (phone && phone.length !== 11) {
      wx.showToast({ title: '请输入正确的手机号', icon: 'none' })
      return
    }

    try {
      const res = await post('/wxUser/register', {
        username,
        password,
        nickname: nickname || username,
        phone
      })
      const data = res.data
      if (data.avatar) {
        data.avatar = fullImageUrl(data.avatar)
      }
      auth.setToken(data.token)
      auth.setUserInfo(data)
      const app = getApp()
      app.setLoginInfo(data.token, data)

      wx.showToast({ title: '注册成功', icon: 'success' })
      setTimeout(() => {
        wx.switchTab({ url: '/pages/index/index' })
      }, 1500)
    } catch (e) {
      // request工具已处理错误提示
    }
  }
})
