/**
 * 写评价页面
 * 星级评分、文字评价、图片上传
 */
const { get, post, uploadFile } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    orderId: '',
    activityId: '',
    activityTitle: '',
    rating: 0,
    ratingTexts: ['很差', '较差', '一般', '不错', '很棒'],
    content: '',
    imageList: [],
    canSubmit: false,
    submitting: false
  },

  onLoad(options) {
    this.setData({
      orderId: options.orderId || '',
      activityId: options.activityId || '',
      activityTitle: decodeURIComponent(options.activityTitle || '')
    })

    if (options.orderId) {
      this.checkAlreadyReviewed(options.orderId)
    }
  },

  async checkAlreadyReviewed(orderId) {
    try {
      const res = await get(`/review/checkOrder/${orderId}`, {}, false)
      if (res.data) {
        wx.showModal({
          title: '提示',
          content: '该订单已评价，不可重复评价',
          showCancel: false,
          success() {
            wx.navigateBack()
          }
        })
      }
    } catch (e) {}
  },

  setRating(e) {
    const value = e.currentTarget.dataset.value
    this.setData({ rating: value })
    this.checkCanSubmit()
  },

  onContentInput(e) {
    this.setData({ content: e.detail.value })
    this.checkCanSubmit()
  },

  checkCanSubmit() {
    const canSubmit = this.data.rating > 0 && this.data.content.trim().length > 0
    this.setData({ canSubmit })
  },

  chooseImage() {
    const remaining = 9 - this.data.imageList.length
    wx.chooseImage({
      count: remaining,
      sizeType: ['compressed'],
      sourceType: ['album', 'camera'],
      success: (res) => {
        const newImages = [...this.data.imageList, ...res.tempFilePaths]
        this.setData({ imageList: newImages.slice(0, 9) })
      }
    })
  },

  deleteImage(e) {
    const index = e.currentTarget.dataset.index
    const list = this.data.imageList
    list.splice(index, 1)
    this.setData({ imageList: list })
  },

  async uploadImages() {
    const urls = []
    for (const filePath of this.data.imageList) {
      if (filePath.startsWith('http') && !filePath.startsWith('http://tmp') && !filePath.startsWith('http://usr')) {
        urls.push(filePath)
        continue
      }
      try {
        const res = await uploadFile(filePath)
        urls.push(res.data || '')
      } catch (e) {}
    }
    return urls.filter(Boolean)
  },

  async submitReview() {
    if (!this.data.canSubmit || this.data.submitting) return
    this.setData({ submitting: true })

    wx.showLoading({ title: '提交中...', mask: true })

    try {
      let imageUrls = []
      if (this.data.imageList.length > 0) {
        imageUrls = await this.uploadImages()
      }

      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id

      await post('/review/add', {
        userId,
        orderId: this.data.orderId,
        activityId: this.data.activityId,
        rating: this.data.rating,
        content: this.data.content,
        images: imageUrls.join(',')
      }, false)

      wx.hideLoading()
      wx.showToast({ title: '评价成功', icon: 'success' })
      setTimeout(() => wx.navigateBack(), 1500)
    } catch (e) {
      wx.hideLoading()
      this.setData({ submitting: false })
    }
  }
})
