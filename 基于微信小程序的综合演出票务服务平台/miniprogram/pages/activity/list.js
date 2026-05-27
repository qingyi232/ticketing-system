/**
 * 活动列表页面
 * 按分类或类型展示活动列表，支持分页加载
 */
const { get, fullImageUrl } = require('../../utils/request')
const { formatChineseDate } = require('../../utils/date')

Page({
  data: {
    categoryId: '',
    type: '',
    activityList: [],
    page: 1,
    pageSize: 10,
    hasMore: true,
    loading: true,
    loadingMore: false
  },

  onLoad(options) {
    if (options.categoryName || options.title) {
      wx.setNavigationBarTitle({ title: options.categoryName || options.title })
    }
    if (options.categoryId) {
      this.setData({ categoryId: options.categoryId })
    }
    if (options.type) {
      this.setData({ type: options.type })
    }
    this.loadList()
  },

  onPullDownRefresh() {
    this.setData({ page: 1, hasMore: true, activityList: [] })
    this.loadList().then(() => {
      wx.stopPullDownRefresh()
    })
  },

  onReachBottom() {
    if (this.data.hasMore && !this.data.loadingMore) {
      this.loadMore()
    }
  },

  async loadList() {
    this.setData({ loading: true })
    try {
      const params = { pageNum: 1, pageSize: this.data.pageSize }
      if (this.data.categoryId) params.categoryId = this.data.categoryId

      const res = await get('/activity/list', params, false)
      const list = (res.data && res.data.list) || []
      const formatted = list.map(item => ({
        ...item,
        coverImage: fullImageUrl(item.coverImage),
        showTime: formatChineseDate(item.startTime)
      }))
      this.setData({
        activityList: formatted,
        hasMore: formatted.length >= this.data.pageSize,
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false, activityList: [] })
    }
  },

  async loadMore() {
    if (this.data.loadingMore) return
    this.setData({ loadingMore: true })
    const nextPage = this.data.page + 1
    try {
      const params = { pageNum: nextPage, pageSize: this.data.pageSize }
      if (this.data.categoryId) params.categoryId = this.data.categoryId

      const res = await get('/activity/list', params, false)
      const list = (res.data && res.data.list) || []
      const formatted = list.map(item => ({
        ...item,
        coverImage: fullImageUrl(item.coverImage),
        showTime: formatChineseDate(item.startTime)
      }))
      this.setData({
        activityList: [...this.data.activityList, ...formatted],
        page: nextPage,
        hasMore: formatted.length >= this.data.pageSize,
        loadingMore: false
      })
    } catch (e) {
      this.setData({ loadingMore: false })
    }
  }
})
