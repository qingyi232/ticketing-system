/**
 * 支付页面 - 仿微信支付流程
 * 流程：确认 → 输入密码 → 处理中 → 结果
 */
const { get, put } = require('../../utils/request')

Page({
  data: {
    step: 'confirm',
    orderId: '',
    orderNo: '',
    totalPrice: '0.00',
    quantity: 1,
    createTime: '',
    payMethod: 'wechat',
    countdown: '30:00',
    remainSeconds: 1800,
    showPwd: false,
    pwdLength: 0,
    paySuccess: false,
    tradeNo: '',
    payTime: ''
  },

  _pwd: '',

  onLoad(options) {
    const now = new Date()
    const timeStr = this.formatTime(now)
    const orderNo = 'T' + now.getFullYear() +
      this.pad(now.getMonth() + 1) + this.pad(now.getDate()) +
      this.pad(now.getHours()) + this.pad(now.getMinutes()) +
      this.pad(now.getSeconds()) +
      Math.floor(Math.random() * 9000 + 1000)

    this.setData({
      orderId: options.orderId || '',
      totalPrice: options.totalPrice || '0.00',
      quantity: options.quantity || 1,
      createTime: timeStr,
      orderNo: orderNo
    })
    this.startCountdown()
  },

  pad(n) {
    return n < 10 ? '0' + n : '' + n
  },

  formatTime(d) {
    return d.getFullYear() + '-' +
      this.pad(d.getMonth() + 1) + '-' +
      this.pad(d.getDate()) + ' ' +
      this.pad(d.getHours()) + ':' +
      this.pad(d.getMinutes()) + ':' +
      this.pad(d.getSeconds())
  },

  startCountdown() {
    this._timer = setInterval(() => {
      let s = this.data.remainSeconds - 1
      if (s <= 0) {
        clearInterval(this._timer)
        wx.showToast({ title: '支付超时，订单已取消', icon: 'none' })
        setTimeout(() => wx.navigateBack(), 2000)
        return
      }
      const min = Math.floor(s / 60)
      const sec = s % 60
      this.setData({
        remainSeconds: s,
        countdown: `${min < 10 ? '0' + min : min}:${sec < 10 ? '0' + sec : sec}`
      })
    }, 1000)
  },

  selectMethod(e) {
    this.setData({ payMethod: e.currentTarget.dataset.method })
  },

  showPasswordDialog() {
    this._pwd = ''
    this.setData({ showPwd: true, pwdLength: 0 })
  },

  hidePasswordDialog() {
    this._pwd = ''
    this.setData({ showPwd: false, pwdLength: 0 })
  },

  onKeyTap(e) {
    if (this._pwd.length >= 6) return
    this._pwd += e.currentTarget.dataset.key
    this.setData({ pwdLength: this._pwd.length })

    if (this._pwd.length === 6) {
      setTimeout(() => this.doPay(), 300)
    }
  },

  onKeyDelete() {
    if (this._pwd.length <= 0) return
    this._pwd = this._pwd.slice(0, -1)
    this.setData({ pwdLength: this._pwd.length })
  },

  async doPay() {
    this.setData({ showPwd: false, step: 'processing' })
    clearInterval(this._timer)

    const tradeNo = 'WX' + Date.now() + Math.floor(Math.random() * 9000 + 1000)

    try {
      await put(`/ticketOrder/pay/${this.data.orderId}`)
      setTimeout(() => {
        this.setData({
          step: 'result',
          paySuccess: true,
          tradeNo: tradeNo,
          payTime: this.formatTime(new Date())
        })
      }, 2000)
    } catch (e) {
      setTimeout(() => {
        this.setData({ step: 'result', paySuccess: false })
      }, 1500)
    }
  },

  viewOrder() {
    wx.redirectTo({ url: `/pages/order/detail?id=${this.data.orderId}` })
  },

  goHome() {
    wx.switchTab({ url: '/pages/index/index' })
  },

  onUnload() {
    if (this._timer) clearInterval(this._timer)
  }
})
