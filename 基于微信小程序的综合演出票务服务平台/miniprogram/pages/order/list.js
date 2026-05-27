/**
 * 我的订单列表页面
 * 按状态筛选订单，支持订单操作
 */
const { get, put, fullImageUrl } = require('../../utils/request')
const { formatDateTime } = require('../../utils/date')
const auth = require('../../utils/auth')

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
    statusList: [
      { label: '全部', value: -1 },
      { label: '待支付', value: 0 },
      { label: '已支付', value: 1 },
      { label: '已核销', value: 2 },
      { label: '退款中', value: 5 },
      { label: '已退款', value: 3 }
    ],
    currentStatus: -1,
    orderList: [],
    loading: true,
    refreshing: false
  },

  onLoad(options) {
    if (options.status) {
      this.setData({ currentStatus: Number(options.status) })
    }
    this.loadOrders()
  },

  onShow() {
    if (this.data.orderList.length > 0) {
      this.loadOrders()
    }
  },

  switchStatus(e) {
    const value = e.currentTarget.dataset.value
    if (value === this.data.currentStatus) return
    this.setData({
      currentStatus: value,
      orderList: [],
      loading: true
    })
    this.loadOrders()
  },

  async loadOrders() {
    try {
      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id
      const params = { userId }
      if (this.data.currentStatus >= 0) {
        params.status = this.data.currentStatus
      }
      const res = await get('/ticketOrder/myOrders', params, false)
      const list = res.data || []
      const formatted = list.map(item => ({
        ...item,
        activityCoverImage: fullImageUrl(item.activityCoverImage),
        statusText: STATUS_MAP[item.status] || '未知',
        showTime: formatDateTime(item.createTime),
        reviewed: false
      }))
      this.setData({
        orderList: formatted,
        loading: false
      })

      this.checkReviewedOrders(formatted)
    } catch (e) {
      this.setData({ loading: false, orderList: [] })
    }
  },

  async checkReviewedOrders(list) {
    const verifiedOrders = list.filter(item => item.status === 2)
    if (verifiedOrders.length === 0) return

    for (let i = 0; i < list.length; i++) {
      if (list[i].status !== 2) continue
      try {
        const res = await get(`/review/checkOrder/${list[i].id}`, {}, false)
        if (res.data) {
          this.setData({ [`orderList[${i}].reviewed`]: true })
        }
      } catch (e) {}
    }
  },

  onRefresh() {
    this.setData({ refreshing: true, orderList: [] })
    this.loadOrders().then(() => {
      this.setData({ refreshing: false })
    })
  },

  goDetail(e) {
    const id = e.currentTarget.dataset.id
    wx.navigateTo({ url: `/pages/order/detail?id=${id}` })
  },

  goPay(e) {
    const item = e.currentTarget.dataset.item
    wx.navigateTo({ url: `/pages/order/pay?orderId=${item.id}&totalPrice=${item.totalAmount}` })
  },

  cancelOrder(e) {
    const item = e.currentTarget.dataset.item
    wx.showModal({
      title: '提示',
      content: '确定要取消该订单吗？',
      success: async (res) => {
        if (res.confirm) {
          try {
            await put(`/ticketOrder/cancel/${item.id}`)
            wx.showToast({ title: '已取消', icon: 'success' })
            this.loadOrders()
          } catch (e) {}
        }
      }
    })
  },

  applyRefund(e) {
    const item = e.currentTarget.dataset.item
    wx.showModal({
      title: '申请退票',
      content: '确定要申请退票吗？提交后需等待管理员审核',
      success: async (res) => {
        if (res.confirm) {
          try {
            await put(`/ticketOrder/refund/${item.id}`)
            wx.showToast({ title: '申请已提交', icon: 'success' })
            this.loadOrders()
          } catch (e) {}
        }
      }
    })
  },

  goReview(e) {
    const item = e.currentTarget.dataset.item
    wx.navigateTo({
      url: `/pages/review/add?orderId=${item.id}&activityId=${item.activityId}&activityTitle=${item.activityName || ''}`
    })
  }
})
