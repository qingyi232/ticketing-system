/**
 * 分类页面
 * 按分类浏览活动列表，支持分页加载
 */
const { get, fullImageUrl } = require('../../utils/request')
const { formatChineseDate } = require('../../utils/date')

Page({
  data: {
    categoryList: [
      { id: 0, name: '全部' }
    ],
    currentCategory: 0,
    activityList: [],
    page: 1,
    pageSize: 10,
    hasMore: true,
    loading: true,
    loadingMore: false,
    refreshing: false
  },

  onLoad() {
    this.loadCategories()
    this.loadActivityList()
  },

  async loadCategories() {
    try {
      const res = await get('/activityCategory/list', {}, false)
      const list = res.data || []
      const categories = [{ id: 0, name: '全部' }, ...list]
      this.setData({ categoryList: categories })
    } catch (e) {
      this.setData({
        categoryList: [
          { id: 0, name: '全部' },
          { id: 1, name: '演唱会' },
          { id: 2, name: '音乐节' },
          { id: 3, name: '话剧' },
          { id: 4, name: '展览' },
          { id: 5, name: '体育' },
          { id: 6, name: '音乐会' },
          { id: 7, name: '脱口秀' }
        ]
      })
    }
  },

  switchCategory(e) {
    const id = e.currentTarget.dataset.id
    if (id === this.data.currentCategory) return
    this.setData({
      currentCategory: id,
      activityList: [],
      page: 1,
      hasMore: true,
      loading: true
    })
    this.loadActivityList()
  },

  async loadActivityList() {
    try {
      const params = {
        pageNum: this.data.page,
        pageSize: this.data.pageSize
      }
      if (this.data.currentCategory > 0) {
        params.categoryId = this.data.currentCategory
      }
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
    if (!this.data.hasMore || this.data.loadingMore) return
    this.setData({ loadingMore: true })
    const nextPage = this.data.page + 1
    try {
      const params = {
        pageNum: nextPage,
        pageSize: this.data.pageSize
      }
      if (this.data.currentCategory > 0) {
        params.categoryId = this.data.currentCategory
      }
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
  },

  onRefresh() {
    this.setData({
      refreshing: true,
      page: 1,
      hasMore: true,
      activityList: []
    })
    this.loadActivityList().then(() => {
      this.setData({ refreshing: false })
    })
  }
})
