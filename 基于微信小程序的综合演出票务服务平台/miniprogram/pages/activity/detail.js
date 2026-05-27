/**
 * 活动详情页面
 * 展示活动完整信息、场次票种选择、购票操作
 */
const { get, post, fullImageUrl } = require('../../utils/request')
const { formatChineseDate, formatDateTime } = require('../../utils/date')
const auth = require('../../utils/auth')

Page({
  data: {
    id: '',
    detail: {},
    sessionList: [],
    ticketList: [],
    recommendList: [],
    selectedSession: 0,
    selectedTicket: -1,
    isWant: false,
    pageLoading: true
  },

  onLoad(options) {
    if (options.id) {
      this.setData({ id: options.id })
      this.loadDetail(options.id)
    }
  },

  async loadDetail(id) {
    this.setData({ pageLoading: true })
    try {
      const res = await get(`/activity/detail/${id}`, {}, false)
      const detail = res.data || {}
      detail.coverImage = fullImageUrl(detail.coverImage)
      detail.showTime = formatChineseDate(detail.startTime)

      if (detail.tags && typeof detail.tags === 'string') {
        detail.tags = detail.tags.split(',')
      }
      if (detail.images && typeof detail.images === 'string') {
        detail.images = detail.images.split(',').map(img => fullImageUrl(img))
      }

      this.setData({ detail })

      await Promise.all([
        this.loadSessions(id),
        this.loadRecommend(id),
        this.checkWantStatus(id)
      ])
    } catch (e) {
      wx.showToast({ title: '加载失败', icon: 'none' })
    }
    this.setData({ pageLoading: false })
  },

  async loadSessions(id) {
    try {
      const res = await get(`/activitySession/list/${id}`, {}, false)
      const sessions = res.data || []
      const formatted = sessions.map(item => ({
        ...item,
        showDate: formatChineseDate(item.startTime || item.date),
        showTime: item.time || ''
      }))
      this.setData({ sessionList: formatted })

      if (formatted.length > 0) {
        this.setData({ selectedSession: 0 })
        this.loadTickets(formatted[0].id)
      }
    } catch (e) {
      this.setData({ sessionList: [] })
    }
  },

  async loadTickets(sessionId) {
    try {
      const res = await get(`/ticketType/list/${sessionId}`, {}, false)
      this.setData({
        ticketList: res.data || [],
        selectedTicket: -1
      })
    } catch (e) {
      this.setData({ ticketList: [] })
    }
  },

  async loadRecommend(id) {
    try {
      const res = await get('/activity/list', { pageNum: 1, pageSize: 5 }, false)
      const list = (res.data && res.data.list) || []
      this.setData({
        recommendList: list.filter(item => item.id != id).map(item => ({
          ...item,
          coverImage: fullImageUrl(item.coverImage),
          showTime: formatChineseDate(item.startTime)
        }))
      })
    } catch (e) {
      this.setData({ recommendList: [] })
    }
  },

  async checkWantStatus(id) {
    if (!auth.isLogin()) return
    try {
      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id
      if (!userId) return
      const res = await get('/userWant/isWanted', { userId, activityId: id }, false)
      this.setData({ isWant: !!res.data })
    } catch (e) {
      // 忽略
    }
  },

  selectSession(e) {
    const index = e.currentTarget.dataset.index
    const session = this.data.sessionList[index]
    this.setData({ selectedSession: index })
    if (session && session.id) {
      this.loadTickets(session.id)
    }
  },

  selectTicket(e) {
    const index = e.currentTarget.dataset.index
    const ticket = this.data.ticketList[index]
    if (ticket && ticket.remainCount <= 0) {
      wx.showToast({ title: '该票种已售罄', icon: 'none' })
      return
    }
    this.setData({ selectedTicket: index })
  },

  async toggleWant() {
    if (!auth.checkLogin()) return
    const userInfo = auth.getUserInfo()
    const userId = userInfo && userInfo.id
    if (!userId) return
    try {
      if (this.data.isWant) {
        await post('/userWant/remove', { userId, activityId: this.data.id })
        this.setData({ isWant: false })
        wx.showToast({ title: '已取消想看', icon: 'success' })
      } else {
        await post('/userWant/add', { userId, activityId: this.data.id })
        this.setData({ isWant: true })
        wx.showToast({ title: '已添加想看', icon: 'success' })
      }
    } catch (e) {
      // 忽略
    }
  },

  buyTicket() {
    if (!auth.checkLogin()) return

    const { sessionList, ticketList, selectedSession, selectedTicket, detail } = this.data
    const hasSeat = detail.hasSeat === 1

    if (sessionList.length > 0 && selectedSession < 0) {
      wx.showToast({ title: '请选择场次', icon: 'none' })
      return
    }
    if (!hasSeat && ticketList.length > 0 && selectedTicket < 0) {
      wx.showToast({ title: '请选择票种', icon: 'none' })
      return
    }

    const session = sessionList[selectedSession] || {}
    const ticket = hasSeat ? (ticketList[0] || {}) : (ticketList[selectedTicket] || {})

    const orderData = {
      activityId: detail.id,
      activityName: detail.name,
      activityCover: detail.coverImage,
      sessionId: session.id,
      sessionName: session.showDate + ' ' + (session.showTime || ''),
      ticketTypeId: ticket.id,
      ticketTypeName: ticket.name || ticket.typeName,
      ticketPrice: ticket.price,
      venue: detail.address
    }

    wx.setStorageSync('orderConfirmData', orderData)

    if (hasSeat) {
      wx.navigateTo({ url: '/pages/seat/index' })
    } else {
      wx.navigateTo({ url: '/pages/order/confirm' })
    }
  },

  goDetail(e) {
    const id = e.currentTarget.dataset.id
    wx.navigateTo({ url: `/pages/activity/detail?id=${id}` })
  },

  onShare() {},

  onShareAppMessage() {
    return {
      title: this.data.detail.name || '精彩演出推荐',
      path: `/pages/activity/detail?id=${this.data.id}`,
      imageUrl: this.data.detail.coverImage
    }
  }
})
