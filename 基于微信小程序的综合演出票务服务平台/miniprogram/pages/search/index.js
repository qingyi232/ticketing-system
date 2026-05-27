/**
 * 搜索页面
 * 支持关键词搜索、热门搜索、搜索历史
 */
const { get, fullImageUrl } = require('../../utils/request')
const { formatChineseDate } = require('../../utils/date')

const HISTORY_KEY = 'search_history'
const MAX_HISTORY = 20

Page({
  data: {
    keyword: '',
    autoFocus: true,
    showResult: false,
    hotSearchList: ['周杰伦', '音乐节', '话剧', '脱口秀', '演唱会', '展览', '体育赛事', '芭蕾舞'],
    historyList: [],
    resultList: [],
    total: 0,
    page: 1,
    pageSize: 10,
    hasMore: true,
    loading: false,
    loadingMore: false
  },

  onLoad() {
    this.loadHistory()
    this.loadHotSearch()
  },

  onShow() {
    this.loadHistory()
  },

  async loadHotSearch() {
    try {
      const res = await get('/hotSearch/list', {}, false)
      const list = res.data || []
      if (list.length > 0) {
        this.setData({
          hotSearchList: list.map(item => item.keyword || item)
        })
      }
    } catch (e) {
      // 使用默认热门搜索
    }
  },

  loadHistory() {
    const history = wx.getStorageSync(HISTORY_KEY) || []
    this.setData({ historyList: history })
  },

  saveHistory(keyword) {
    let history = wx.getStorageSync(HISTORY_KEY) || []
    history = history.filter(item => item !== keyword)
    history.unshift(keyword)
    if (history.length > MAX_HISTORY) {
      history = history.slice(0, MAX_HISTORY)
    }
    wx.setStorageSync(HISTORY_KEY, history)
    this.setData({ historyList: history })
  },

  clearHistory() {
    wx.showModal({
      title: '提示',
      content: '确定清空搜索历史吗？',
      success: (res) => {
        if (res.confirm) {
          wx.removeStorageSync(HISTORY_KEY)
          this.setData({ historyList: [] })
        }
      }
    })
  },

  onInput(e) {
    this.setData({ keyword: e.detail.value })
    if (!e.detail.value) {
      this.setData({ showResult: false, resultList: [] })
    }
  },

  clearInput() {
    this.setData({
      keyword: '',
      showResult: false,
      resultList: []
    })
  },

  onTagTap(e) {
    const keyword = e.currentTarget.dataset.keyword
    this.setData({ keyword })
    this.doSearch()
  },

  async doSearch() {
    const keyword = this.data.keyword.trim()
    if (!keyword) {
      wx.showToast({ title: '请输入搜索内容', icon: 'none' })
      return
    }
    this.saveHistory(keyword)
    this.setData({
      showResult: true,
      loading: true,
      resultList: [],
      page: 1,
      hasMore: true
    })
    try {
      const res = await get('/activity/list', {
        name: keyword,
        pageNum: 1,
        pageSize: this.data.pageSize
      }, false)
      const list = (res.data && res.data.list) || []
      const total = (res.data && res.data.total) || list.length
      const formatted = list.map(item => ({
        ...item,
        coverImage: fullImageUrl(item.coverImage),
        showTime: formatChineseDate(item.startTime)
      }))
      this.setData({
        resultList: formatted,
        total,
        hasMore: formatted.length >= this.data.pageSize,
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false, resultList: [] })
    }
  },

  async loadMore() {
    if (!this.data.hasMore || this.data.loadingMore) return
    this.setData({ loadingMore: true })
    const nextPage = this.data.page + 1
    try {
      const res = await get('/activity/list', {
        name: this.data.keyword,
        pageNum: nextPage,
        pageSize: this.data.pageSize
      }, false)
      const list = (res.data && res.data.list) || []
      const formatted = list.map(item => ({
        ...item,
        coverImage: fullImageUrl(item.coverImage),
        showTime: formatChineseDate(item.startTime)
      }))
      this.setData({
        resultList: [...this.data.resultList, ...formatted],
        page: nextPage,
        hasMore: formatted.length >= this.data.pageSize,
        loadingMore: false
      })
    } catch (e) {
      this.setData({ loadingMore: false })
    }
  }
})
