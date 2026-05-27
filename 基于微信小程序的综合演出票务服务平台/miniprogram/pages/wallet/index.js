/**
 * 票夹页面（tabBar页）
 * 展示用户持有的票券，按未使用/已使用/已失效分类
 */
const { get, fullImageUrl } = require('../../utils/request')
const { formatDateTime } = require('../../utils/date')
const auth = require('../../utils/auth')

const STATUS_MAP = {
  0: '待支付',
  1: '可使用',
  2: '已核销',
  3: '已退款',
  4: '已取消',
  5: '退款审核中'
}

Page({
  data: {
    currentTab: 0,
    ticketList: [],
    allOrders: [],
    unusedCount: 0,
    loading: true,
    refreshing: false
  },

  onShow() {
    this.loadOrders()
  },

  switchTab(e) {
    const tab = Number(e.currentTarget.dataset.tab)
    if (tab === this.data.currentTab) return
    this.setData({ currentTab: tab })
    this.filterOrders()
  },

  async loadOrders() {
    const userInfo = auth.getUserInfo()
    if (!userInfo || !userInfo.id) {
      this.setData({ loading: false, ticketList: [], allOrders: [] })
      return
    }
    this.setData({ loading: true })
    try {
      const res = await get('/ticketOrder/myOrders', { userId: userInfo.id }, false)
      const list = res.data || []
      const formatted = list.map(item => ({
        ...item,
        activityCoverImage: fullImageUrl(item.activityCoverImage),
        statusText: STATUS_MAP[item.status] || '未知',
        showTime: formatDateTime(item.createTime),
        expired: item.status === 3 || item.status === 4
      }))
      const unusedCount = formatted.filter(o => o.status === 1 || o.status === 5).length
      this.setData({ allOrders: formatted, unusedCount, loading: false })
      this.filterOrders()
    } catch (e) {
      this.setData({ loading: false, ticketList: [], allOrders: [] })
    }
  },

  filterOrders() {
    const { allOrders, currentTab } = this.data
    let filtered = []
    if (currentTab === 0) {
      filtered = allOrders.filter(o => o.status === 1 || o.status === 5)
    } else if (currentTab === 1) {
      filtered = allOrders.filter(o => o.status === 2)
    } else {
      filtered = allOrders.filter(o => o.status === 3 || o.status === 4)
    }
    this.setData({ ticketList: filtered })
  },

  goDetail(e) {
    const id = e.currentTarget.dataset.id
    wx.navigateTo({ url: `/pages/order/detail?id=${id}` })
  },

  goHome() {
    wx.switchTab({ url: '/pages/index/index' })
  },

  onRefresh() {
    this.setData({ refreshing: true })
    this.loadOrders().then(() => {
      this.setData({ refreshing: false })
    })
  }
})
