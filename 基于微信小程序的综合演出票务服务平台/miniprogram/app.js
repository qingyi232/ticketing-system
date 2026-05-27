/**
 * 小程序全局入口文件
 * 负责初始化全局数据、检查登录状态等
 */
App({
  onLaunch() {
    // 检查登录状态
    this.checkLoginStatus()
  },

  /**
   * 检查本地存储中的登录状态
   */
  checkLoginStatus() {
    const token = wx.getStorageSync('token')
    const userInfo = wx.getStorageSync('userInfo')
    if (token && userInfo) {
      this.globalData.isLogin = true
      this.globalData.token = token
      this.globalData.userInfo = userInfo
    }
  },

  /**
   * 设置登录信息
   */
  setLoginInfo(token, userInfo) {
    this.globalData.isLogin = true
    this.globalData.token = token
    this.globalData.userInfo = userInfo
    wx.setStorageSync('token', token)
    wx.setStorageSync('userInfo', userInfo)
  },

  /**
   * 清除登录信息
   */
  clearLoginInfo() {
    this.globalData.isLogin = false
    this.globalData.token = ''
    this.globalData.userInfo = null
    wx.removeStorageSync('token')
    wx.removeStorageSync('userInfo')
  },

  // 全局数据
  globalData: {
    isLogin: false,
    token: '',
    userInfo: null,
    baseUrl: 'http://localhost:8086/api'
  }
})
