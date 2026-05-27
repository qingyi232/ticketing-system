/**
 * 我的页面
 * 展示用户信息、快捷入口、订单状态、菜单列表
 */
const auth = require('../../utils/auth')

Page({
  data: {
    isLogin: false,
    userInfo: null,
    orderCount: {
      unpaid: 0,
      paid: 0,
      used: 0,
      refunded: 0
    }
  },

  onShow() {
    this.checkLogin()
  },

  checkLogin() {
    const isLogin = auth.isLogin()
    const userInfo = auth.getUserInfo()
    this.setData({ isLogin, userInfo })
  },

  goLogin() {
    wx.navigateTo({ url: '/pages/login/index' })
  },

  goProfile() {
    if (!auth.checkLogin()) return
    wx.navigateTo({ url: '/pages/profile/index' })
  },

  goWant() {
    wx.switchTab({ url: '/pages/want/index' })
  },

  goWallet() {
    wx.switchTab({ url: '/pages/wallet/index' })
  },

  goPage(e) {
    if (!auth.checkLogin()) return
    const url = e.currentTarget.dataset.url
    wx.navigateTo({ url })
  },

  goOrderList(e) {
    if (!auth.checkLogin()) return
    const status = e.currentTarget.dataset.status
    wx.navigateTo({ url: `/pages/order/list?status=${status}` })
  },

  showAbout() {
    wx.showModal({
      title: '关于我们',
      content: '综合演出票务服务平台 v1.0.0\n为您提供优质的演出票务服务',
      showCancel: false,
      confirmText: '知道了'
    })
  },

  logout() {
    wx.showModal({
      title: '提示',
      content: '确定要退出登录吗？',
      success: (res) => {
        if (res.confirm) {
          auth.clearAuth()
          this.setData({
            isLogin: false,
            userInfo: null,
            orderCount: { unpaid: 0, paid: 0, used: 0, refunded: 0 }
          })
          wx.showToast({ title: '已退出登录', icon: 'success' })
        }
      }
    })
  }
})
