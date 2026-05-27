/**
 * 我的评价列表页面
 */
const { get } = require('../../utils/request')
const { getRelativeTime } = require('../../utils/date')
const auth = require('../../utils/auth')

Page({
  data: {
    reviewList: [],
    page: 1,
    pageSize: 10,
    hasMore: true,
    loading: true
  },

  onLoad() {
    this.loadList()
  },

  async loadList() {
    this.setData({ loading: true })
    try {
      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id
      const res = await get('/review/page', {
        userId,
        pageNum: this.data.page,
        pageSize: this.data.pageSize
      }, false)
      const list = (res.data && res.data.list) || []
      const formatted = list.map(item => ({
        ...item,
        createTimeText: getRelativeTime(item.createTime),
        imageList: item.images ? item.images.split(',').filter(Boolean) : []
      }))
      this.setData({
        reviewList: formatted,
        hasMore: formatted.length >= this.data.pageSize,
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false, reviewList: [] })
    }
  },

  goActivity(e) {
    const id = e.currentTarget.dataset.id
    if (id) {
      wx.navigateTo({ url: `/pages/activity/detail?id=${id}` })
    }
  },

  previewImage(e) {
    const { urls, current } = e.currentTarget.dataset
    wx.previewImage({ urls, current })
  },

  onReachBottom() {
    if (!this.data.hasMore) return
    const nextPage = this.data.page + 1
    const userInfo = auth.getUserInfo()
    const userId = userInfo && userInfo.id
    get('/review/page', { userId, pageNum: nextPage, pageSize: this.data.pageSize }, false).then(res => {
      const list = (res.data && res.data.list) || []
      const formatted = list.map(item => ({
        ...item,
        createTimeText: getRelativeTime(item.createTime),
        imageList: item.images ? item.images.split(',').filter(Boolean) : []
      }))
      this.setData({
        reviewList: [...this.data.reviewList, ...formatted],
        page: nextPage,
        hasMore: formatted.length >= this.data.pageSize
      })
    })
  }
})
