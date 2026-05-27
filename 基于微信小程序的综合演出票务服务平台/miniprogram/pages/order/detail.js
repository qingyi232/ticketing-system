/**
 * 订单详情页面
 * 展示订单完整信息、二维码、操作按钮
 */
const { get, put, fullImageUrl } = require('../../utils/request')
const { formatDateTime } = require('../../utils/date')
const { renderQRCode } = require('../../utils/qrcode')

const STATUS_MAP = {
  0: '待支付',
  1: '已支付',
  2: '已核销',
  3: '已退款',
  4: '已取消',
  5: '退款审核中'
}

Page({
  data: {
    orderId: '',
    order: {},
    pageLoading: true,
    reviewed: false
  },

  onLoad(options) {
    if (options.id) {
      this.setData({ orderId: options.id })
      this.loadDetail(options.id)
    }
  },

  onShow() {
    if (this.data.orderId && !this.data.pageLoading) {
      this.checkReviewed(this.data.orderId)
    }
  },

  async loadDetail(id) {
    this.setData({ pageLoading: true })
    try {
      const res = await get(`/ticketOrder/detail/${id}`, {}, false)
      const order = res.data || {}
      order.activityCoverImage = fullImageUrl(order.activityCoverImage)
      order.statusText = STATUS_MAP[order.status] || '未知'
      order.createTimeText = formatDateTime(order.createTime)
      order.payTimeText = formatDateTime(order.payTime)
      this.setData({ order })

      if (order.status === 1 && order.qrCode) {
        this.drawQrCode(order.qrCode)
      }

      if (order.status === 2) {
        this.checkReviewed(id)
      }
    } catch (e) {
      wx.showToast({ title: '加载失败', icon: 'none' })
    }
    this.setData({ pageLoading: false })
  },

  async checkReviewed(orderId) {
    try {
      const res = await get(`/review/checkOrder/${orderId}`, {}, false)
      const reviewed = !!(res.data)
      this.setData({ reviewed })
    } catch (e) {
      this.setData({ reviewed: false })
    }
  },

  goActivity() {
    const id = this.data.order.activityId
    if (id) {
      wx.navigateTo({ url: `/pages/activity/detail?id=${id}` })
    }
  },

  goPay() {
    const { orderId, order } = this.data
    wx.navigateTo({
      url: `/pages/order/pay?orderId=${orderId}&totalPrice=${order.totalAmount}`
    })
  },

  cancelOrder() {
    wx.showModal({
      title: '提示',
      content: '确定要取消该订单吗？',
      success: async (res) => {
        if (res.confirm) {
          try {
            await put(`/ticketOrder/cancel/${this.data.orderId}`)
            wx.showToast({ title: '已取消', icon: 'success' })
            this.loadDetail(this.data.orderId)
          } catch (e) {}
        }
      }
    })
  },

  applyRefund() {
    wx.showModal({
      title: '申请退票',
      content: '确定要申请退票吗？提交后需等待管理员审核',
      success: async (res) => {
        if (res.confirm) {
          try {
            await put(`/ticketOrder/refund/${this.data.orderId}`)
            wx.showToast({ title: '申请已提交', icon: 'success' })
            this.loadDetail(this.data.orderId)
          } catch (e) {}
        }
      }
    })
  },

  goReview() {
    const { order, orderId } = this.data
    wx.navigateTo({
      url: `/pages/review/add?orderId=${orderId}&activityId=${order.activityId}&activityTitle=${order.activityName || ''}`
    })
  },

  drawQrCode(code) {
    setTimeout(() => {
      const query = wx.createSelectorQuery().in(this)
      query.select('#qrCanvas')
        .fields({ node: true, size: true })
        .exec((res) => {
          if (!res || !res[0] || !res[0].node) return
          const canvas = res[0].node
          renderQRCode(canvas, code, 220, {
            bgColor: '#ffffff',
            fgColor: '#000000',
            margin: 8,
          })
        })
    }, 300)
  }
})
