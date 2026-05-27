/**
 * 订单确认页面
 * 展示订单信息、数量选择（非选座模式）、联系人填写、提交订单
 */
const { post } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    orderData: {},
    quantity: 1,
    contactName: '',
    contactPhone: '',
    contactIdCard: '',
    serviceFee: 0,
    totalPrice: '0.00',
    hasSeat: false,
    seatInfo: ''
  },

  onLoad() {
    const orderData = wx.getStorageSync('orderConfirmData')
    if (!orderData) {
      wx.showToast({ title: '订单数据异常', icon: 'none' })
      setTimeout(() => wx.navigateBack(), 1500)
      return
    }
    const userInfo = auth.getUserInfo()
    const hasSeat = !!orderData.hasSeat

    this.setData({
      orderData,
      hasSeat,
      seatInfo: orderData.seatInfo || '',
      quantity: hasSeat ? (orderData.quantity || 1) : 1,
      contactPhone: (userInfo && userInfo.phone) || '',
      contactName: (userInfo && userInfo.nickname) || ''
    })

    if (hasSeat && orderData.totalPrice) {
      this.setData({ totalPrice: orderData.totalPrice })
    } else {
      this.calcPrice()
    }
  },

  calcPrice() {
    if (this.data.hasSeat) return
    const price = Number(this.data.orderData.ticketPrice) || 0
    const qty = this.data.quantity
    const total = (price * qty + this.data.serviceFee).toFixed(2)
    this.setData({ totalPrice: total })
  },

  decreaseQty() {
    if (this.data.hasSeat) return
    if (this.data.quantity <= 1) return
    this.setData({ quantity: this.data.quantity - 1 })
    this.calcPrice()
  },

  increaseQty() {
    if (this.data.hasSeat) return
    if (this.data.quantity >= 6) {
      wx.showToast({ title: '每单最多购买6张', icon: 'none' })
      return
    }
    this.setData({ quantity: this.data.quantity + 1 })
    this.calcPrice()
  },

  onNameInput(e) {
    this.setData({ contactName: e.detail.value })
  },

  onPhoneInput(e) {
    this.setData({ contactPhone: e.detail.value })
  },

  onIdCardInput(e) {
    this.setData({ contactIdCard: e.detail.value })
  },

  async submitOrder() {
    const { contactName, contactPhone, orderData, quantity, totalPrice, hasSeat } = this.data

    if (!contactName.trim()) {
      wx.showToast({ title: '请输入联系人姓名', icon: 'none' })
      return
    }
    if (!contactPhone || contactPhone.length !== 11) {
      wx.showToast({ title: '请输入正确的手机号', icon: 'none' })
      return
    }

    const userInfo = auth.getUserInfo()
    const userId = userInfo && userInfo.id

    try {
      const unitPrice = Number(orderData.ticketPrice) || 0
      const createData = {
        userId: userId,
        activityId: orderData.activityId,
        sessionId: orderData.sessionId,
        ticketTypeId: orderData.ticketTypeId,
        quantity: quantity,
        unitPrice: unitPrice,
        totalAmount: Number(totalPrice),
        contactName: contactName,
        contactPhone: contactPhone
      }

      if (hasSeat && orderData.seatIds) {
        createData.seatIds = orderData.seatIds
      }

      const res = await post('/ticketOrder/create', createData)

      const orderId = res.data && (res.data.id || res.data.orderId || res.data)
      wx.removeStorageSync('orderConfirmData')
      wx.redirectTo({ url: `/pages/order/pay?orderId=${orderId}&totalPrice=${totalPrice}&quantity=${quantity}` })
    } catch (e) {}
  }
})
