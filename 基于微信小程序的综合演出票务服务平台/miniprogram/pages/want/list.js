/**
 * 我的想看列表页面
 * 展示用户收藏的活动，支持取消收藏
 */
const { get, post, fullImageUrl } = require('../../utils/request')
const { formatChineseDate } = require('../../utils/date')
const auth = require('../../utils/auth')

Page({
  data: {
    wantList: [],
    loading: true
  },

  onLoad() {
    this.loadList()
  },

  onShow() {
    if (this.data.wantList.length > 0) {
      this.loadList()
    }
  },

  async loadList() {
    this.setData({ loading: true })
    try {
      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id
      const res = await get(`/userWant/list/${userId}`, {}, false)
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
            const userId = userInfo && userInfo.id
            const activityId = item.activityId || id
            await post('/userWant/remove', { userId, activityId })
            const list = this.data.wantList
            list.splice(index, 1)
            this.setData({ wantList: list })
            wx.showToast({ title: '已取消', icon: 'success' })
          } catch (e) {}
        }
      }
    })
  },

  goHome() {
    wx.switchTab({ url: '/pages/index/index' })
  }
})
