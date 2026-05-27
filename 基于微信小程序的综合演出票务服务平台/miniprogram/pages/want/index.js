/**
 * 想看页面（tabBar页）
 * 顶部演出/电影切换，展示用户想看的活动列表
 */
const { get, post, fullImageUrl } = require('../../utils/request')
const { formatChineseDate } = require('../../utils/date')
const auth = require('../../utils/auth')

Page({
  data: {
    currentTab: 0,
    wantList: [],
    loading: true,
    refreshing: false
  },

  onShow() {
    this.loadList()
  },

  switchTab(e) {
    const tab = Number(e.currentTarget.dataset.tab)
    if (tab === this.data.currentTab) return
    this.setData({
      currentTab: tab,
      wantList: [],
      loading: true
    })
    this.loadList()
  },

  async loadList() {
    const userInfo = auth.getUserInfo()
    if (!userInfo || !userInfo.id) {
      this.setData({ loading: false, wantList: [] })
      return
    }
    this.setData({ loading: true })
    try {
      const res = await get(`/userWant/list/${userInfo.id}`, {}, false)
      const list = res.data || []
      const formatted = list.map(item => ({
        ...item,
        id: item.activityId,
        name: item.activityName,
        coverImage: fullImageUrl(item.activityCoverImage),
        minPrice: item.activityMinPrice,
        address: item.activityAddress || item.activityVenueName,
        city: item.activityCity,
        startTime: item.activityStartTime,
        showTime: formatChineseDate(item.activityStartTime || item.createTime)
      }))
      this.setData({
        wantList: formatted,
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false, wantList: [] })
    }
  },

  removeWant(e) {
    const { id, index } = e.currentTarget.dataset
    const item = this.data.wantList[index]
    wx.showModal({
      title: '提示',
      content: '确定取消想看吗？',
      success: async (res) => {
        if (res.confirm) {
          try {
            const userInfo = auth.getUserInfo()
            const activityId = item.activityId || id
            await post('/userWant/remove', { userId: userInfo.id, activityId })
            const list = this.data.wantList
            list.splice(index, 1)
            this.setData({ wantList: list })
            wx.showToast({ title: '已取消', icon: 'success' })
          } catch (e) {}
        }
      }
    })
  },

  goDetail(e) {
    const id = e.currentTarget.dataset.id
    wx.navigateTo({ url: `/pages/activity/detail?id=${id}` })
  },

  onRefresh() {
    this.setData({ refreshing: true })
    this.loadList().then(() => {
      this.setData({ refreshing: false })
    })
  }
})
