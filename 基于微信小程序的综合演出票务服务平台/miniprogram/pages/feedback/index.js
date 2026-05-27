/**
 * 意见反馈页面
 * 提交反馈 + 查看我的反馈进度
 */
const { get, post, uploadFile, fullImageUrl } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    currentTab: 0,
    content: '',
    imageList: [],
    contact: '',
    canSubmit: false,
    myList: [],
    listLoading: false
  },

  switchTab(e) {
    const tab = Number(e.currentTarget.dataset.tab)
    this.setData({ currentTab: tab })
    if (tab === 1) {
      this.loadMyList()
    }
  },

  /** 加载我的反馈列表 */
  async loadMyList() {
    const userInfo = auth.getUserInfo()
    if (!userInfo || !userInfo.id) return
    this.setData({ listLoading: true })
    try {
      const res = await get('/feedback/list/' + userInfo.id)
      const list = (res.data || res || []).map(item => {
        const imageArr = item.images
          ? item.images.split(',').filter(Boolean).map(img => fullImageUrl(img))
          : []
        return { ...item, imageArr }
      })
      this.setData({ myList: list })
    } catch (e) {
      console.error('加载反馈列表失败', e)
    }
    this.setData({ listLoading: false })
  },

  previewImage(e) {
    const { urls, current } = e.currentTarget.dataset
    wx.previewImage({ current, urls })
  },

  onContentInput(e) {
    const content = e.detail.value
    this.setData({ content, canSubmit: content.trim().length > 0 })
  },

  onContactInput(e) {
    this.setData({ contact: e.detail.value })
  },

  chooseImage() {
    const remaining = 4 - this.data.imageList.length
    wx.chooseImage({
      count: remaining,
      sizeType: ['compressed'],
      sourceType: ['album', 'camera'],
      success: (res) => {
        const newImages = [...this.data.imageList, ...res.tempFilePaths]
        this.setData({ imageList: newImages.slice(0, 4) })
      }
    })
  },

  deleteImage(e) {
    const index = e.currentTarget.dataset.index
    const list = this.data.imageList
    list.splice(index, 1)
    this.setData({ imageList: list })
  },

  async submitFeedback() {
    const content = this.data.content.trim()
    if (!content) {
      wx.showToast({ title: '请输入反馈内容', icon: 'none' })
      return
    }

    wx.showLoading({ title: '提交中...', mask: true })

    try {
      let imageUrls = []
      for (const filePath of this.data.imageList) {
        if (filePath.startsWith('http') && !filePath.startsWith('http://tmp') && !filePath.startsWith('http://usr')) {
          imageUrls.push(filePath)
          continue
        }
        try {
          const res = await uploadFile(filePath)
          imageUrls.push(res.data || '')
        } catch (e) {}
      }

      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id

      await post('/feedback/add', {
        userId,
        content,
        images: imageUrls.filter(Boolean).join(','),
        contact: this.data.contact
      }, false)

      wx.hideLoading()
      wx.showToast({ title: '提交成功', icon: 'success' })

      this.setData({
        content: '',
        imageList: [],
        contact: '',
        canSubmit: false,
        currentTab: 1
      })
      this.loadMyList()
    } catch (e) {
      wx.hideLoading()
    }
  }
})
