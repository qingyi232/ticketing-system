/**
 * 收货地址列表页面
 * 展示地址列表，支持增删改、设置默认
 */
const { get, put, del } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    addressList: [],
    loading: true
  },

  onShow() {
    this.loadList()
  },

  async loadList() {
    this.setData({ loading: true })
    try {
      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id
      const res = await get(`/userAddress/list/${userId}`, {}, false)
      this.setData({
        addressList: res.data || [],
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false, addressList: [] })
    }
  },

  addAddress() {
    wx.navigateTo({ url: '/pages/address/edit' })
  },

  editAddress(e) {
    const item = e.currentTarget.dataset.item
    wx.setStorageSync('editAddress', item)
    wx.navigateTo({ url: `/pages/address/edit?id=${item.id}` })
  },

  async setDefault(e) {
    const id = e.currentTarget.dataset.id
    try {
      const userInfo = auth.getUserInfo()
      const userId = userInfo && userInfo.id
      await put('/userAddress/setDefault', { userId, id })
      wx.showToast({ title: '设置成功', icon: 'success' })
      this.loadList()
    } catch (e) {}
  },

  deleteAddress(e) {
    const id = e.currentTarget.dataset.id
    wx.showModal({
      title: '提示',
      content: '确定删除该地址吗？',
      success: async (res) => {
        if (res.confirm) {
          try {
            await del(`/userAddress/delete/${id}`)
            wx.showToast({ title: '已删除', icon: 'success' })
            this.loadList()
          } catch (e) {}
        }
      }
    })
  }
})
