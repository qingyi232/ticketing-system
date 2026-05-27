/**
 * 首页
 * 展示轮播图、分类导航、热门活动、推荐活动列表
 */
const { get, fullImageUrl } = require('../../utils/request')
const { formatChineseDate } = require('../../utils/date')

Page({
  data: {
    bannerList: [],
    categoryList: [],
    hotList: [],
    recommendList: [],
    loading: true
  },

  onLoad() {
    this.loadData()
  },

  onPullDownRefresh() {
    this.setData({ recommendList: [] })
    this.loadData().then(() => {
      wx.stopPullDownRefresh()
    })
  },

  onReachBottom() {
    // 首页不再支持无限下拉加载，底部有查看更多按钮
  },

  async loadData() {
    this.setData({ loading: true })
    await Promise.all([
      this.loadBanners(),
      this.loadCategories(),
      this.loadHotList(),
      this.loadRecommendList()
    ])
    this.setData({ loading: false })
  },

  async loadBanners() {
    try {
      const res = await get('/banner/list', {}, false)
      const list = (res.data || []).map(item => {
        const img = fullImageUrl(item.image)
        return { ...item, image: img, imageUrl: img, activityId: item.linkId }
      })
      this.setData({
        bannerList: list.length > 0 ? list : [
          { id: 1, image: '/assets/images/default-poster.png', imageUrl: '/assets/images/default-poster.png', linkId: 1, activityId: 1 },
          { id: 2, image: '/assets/images/default-poster.png', imageUrl: '/assets/images/default-poster.png', linkId: 2, activityId: 2 },
          { id: 3, image: '/assets/images/default-poster.png', imageUrl: '/assets/images/default-poster.png', linkId: 3, activityId: 3 }
        ]
      })
    } catch (e) {
      this.setData({
        bannerList: [
          { id: 1, image: '/assets/images/default-poster.png', imageUrl: '/assets/images/default-poster.png', linkId: 1, activityId: 1 },
          { id: 2, image: '/assets/images/default-poster.png', imageUrl: '/assets/images/default-poster.png', linkId: 2, activityId: 2 },
          { id: 3, image: '/assets/images/default-poster.png', imageUrl: '/assets/images/default-poster.png', linkId: 3, activityId: 3 }
        ]
      })
    }
  },

  async loadCategories() {
    try {
      const res = await get('/activityCategory/list', {}, false)
      const list = res.data || []
      if (list.length > 0) {
        const catIcons = ['/assets/icons/cat-concert.png', '/assets/icons/cat-festival.png', '/assets/icons/cat-drama.png', '/assets/icons/cat-exhibit.png', '/assets/icons/cat-sport.png', '/assets/icons/cat-classical.png', '/assets/icons/cat-comedy.png', '/assets/icons/cat-more.png']
        const bgColors = ['#dbeafe', '#fce7f3', '#d1fae5', '#fef3c7', '#e0e7ff', '#ede9fe', '#ccfbf1', '#f3f4f6']
        const categories = list.map((item, index) => ({
          ...item,
          icon: catIcons[index % catIcons.length],
          bgColor: bgColors[index % bgColors.length]
        }))
        categories.push({ id: 0, name: '更多', icon: '/assets/icons/cat-more.png', bgColor: '#f3f4f6' })
        this.setData({ categoryList: categories })
      } else {
        this.setData({
          categoryList: [
            { id: 1, name: '演唱会', icon: '/assets/icons/cat-concert.png', bgColor: '#dbeafe' },
            { id: 2, name: '音乐节', icon: '/assets/icons/cat-festival.png', bgColor: '#fce7f3' },
            { id: 3, name: '话剧', icon: '/assets/icons/cat-drama.png', bgColor: '#d1fae5' },
            { id: 4, name: '展览', icon: '/assets/icons/cat-exhibit.png', bgColor: '#fef3c7' },
            { id: 5, name: '体育', icon: '/assets/icons/cat-sport.png', bgColor: '#e0e7ff' },
            { id: 6, name: '音乐会', icon: '/assets/icons/cat-classical.png', bgColor: '#ede9fe' },
            { id: 7, name: '脱口秀', icon: '/assets/icons/cat-comedy.png', bgColor: '#ccfbf1' },
            { id: 8, name: '更多', icon: '/assets/icons/cat-more.png', bgColor: '#f3f4f6' }
          ]
        })
      }
    } catch (e) {
      this.setData({
        categoryList: [
          { id: 1, name: '演唱会', icon: '/assets/icons/cat-concert.png', bgColor: '#dbeafe' },
          { id: 2, name: '音乐节', icon: '/assets/icons/cat-festival.png', bgColor: '#fce7f3' },
          { id: 3, name: '话剧', icon: '/assets/icons/cat-drama.png', bgColor: '#d1fae5' },
          { id: 4, name: '展览', icon: '/assets/icons/cat-exhibit.png', bgColor: '#fef3c7' },
          { id: 5, name: '体育', icon: '/assets/icons/cat-sport.png', bgColor: '#e0e7ff' },
          { id: 6, name: '音乐会', icon: '/assets/icons/cat-classical.png', bgColor: '#ede9fe' },
          { id: 7, name: '脱口秀', icon: '/assets/icons/cat-comedy.png', bgColor: '#ccfbf1' },
          { id: 8, name: '更多', icon: '/assets/icons/cat-more.png', bgColor: '#f3f4f6' }
        ]
      })
    }
  },

  async loadHotList() {
    try {
      const res = await get('/activity/list', { pageNum: 1, pageSize: 3 }, false)
      const list = (res.data && res.data.list) || []
      const formatted = list.map(item => ({
        ...item,
        coverImage: fullImageUrl(item.coverImage),
        showTime: formatChineseDate(item.startTime)
      }))
      this.setData({ hotList: formatted })
    } catch (e) {
      this.setData({ hotList: [] })
    }
  },

  async loadRecommendList() {
    try {
      const res = await get('/activity/list', {
        pageNum: 1,
        pageSize: 4
      }, false)
      const list = (res.data && res.data.list) || []
      const formatted = list.map(item => ({
        ...item,
        coverImage: fullImageUrl(item.coverImage),
        showTime: formatChineseDate(item.startTime)
      }))
      this.setData({ recommendList: formatted })
    } catch (e) {
      this.setData({ recommendList: [] })
    }
  },

  onBannerTap(e) {
    const item = e.currentTarget.dataset.item
    const activityId = item.linkId || item.activityId
    if (activityId) {
      wx.navigateTo({ url: `/pages/activity/detail?id=${activityId}` })
    }
  },

  goSearch() {
    wx.navigateTo({ url: '/pages/search/index' })
  },

  goCategory(e) {
    const item = e.currentTarget.dataset.item
    if (item.name === '更多') {
      wx.navigateTo({ url: '/pages/category/index' })
    } else {
      wx.navigateTo({
        url: `/pages/activity/list?categoryId=${item.id}&categoryName=${item.name}`
      })
    }
  },

  goHotList() {
    wx.navigateTo({ url: '/pages/activity/list?type=hot&title=热门活动' })
  },

  goRecommendList() {
    wx.navigateTo({ url: '/pages/activity/list?type=recommend&title=为你推荐' })
  },

  goDetail(e) {
    const id = e.currentTarget.dataset.id
    wx.navigateTo({ url: `/pages/activity/detail?id=${id}` })
  },

  onShareAppMessage() {
    return {
      title: '演出票务平台 - 精彩演出等你来',
      path: '/pages/index/index'
    }
  }
})
