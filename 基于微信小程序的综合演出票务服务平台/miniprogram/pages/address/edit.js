/**
 * 编辑地址页面
 * 新增或编辑收货地址
 */
const { post, put } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    id: '',
    contactName: '',
    phone: '',
    region: [],
    detail: '',
    isDefault: false,
    isEdit: false
  },

  onLoad(options) {
    if (options.id) {
      this.setData({ isEdit: true, id: options.id })
      wx.setNavigationBarTitle({ title: '编辑地址' })
      const address = wx.getStorageSync('editAddress')
      if (address) {
        this.setData({
          contactName: address.contactName || '',
          phone: address.phone || '',
          region: address.province ? [address.province, address.city, address.district] : (address.region ? address.region.split(' ') : []),
          detail: address.detail || '',
          isDefault: !!address.isDefault
        })
        wx.removeStorageSync('editAddress')
      }
    } else {
      wx.setNavigationBarTitle({ title: '新增地址' })
    }
  },

  onNameInput(e) { this.setData({ contactName: e.detail.value }) },
  onPhoneInput(e) { this.setData({ phone: e.detail.value }) },
  onDetailInput(e) { this.setData({ detail: e.detail.value }) },

  onRegionChange(e) {
    this.setData({ region: e.detail.value })
  },

  onDefaultChange(e) {
    this.setData({ isDefault: e.detail.value })
  },

  async saveAddress() {
    const { contactName, phone, region, detail } = this.data

    if (!contactName.trim()) {
      wx.showToast({ title: '请输入联系人姓名', icon: 'none' })
      return
    }
    if (!phone || phone.length !== 11) {
      wx.showToast({ title: '请输入正确的手机号', icon: 'none' })
      return
    }
    if (region.length === 0) {
      wx.showToast({ title: '请选择所在地区', icon: 'none' })
      return
    }
    if (!detail.trim()) {
      wx.showToast({ title: '请输入详细地址', icon: 'none' })
      return
    }

    const userInfo = auth.getUserInfo()
    const userId = userInfo && userInfo.id

    const data = {
      userId,
      contactName,
      phone,
      province: region[0] || '',
      city: region[1] || '',
      district: region[2] || '',
      detail,
      isDefault: this.data.isDefault ? 1 : 0
    }

    try {
      if (this.data.isEdit) {
        data.id = this.data.id
        await put('/userAddress/update', data)
      } else {
        await post('/userAddress/add', data)
      }
      wx.showToast({ title: '保存成功', icon: 'success' })
      setTimeout(() => wx.navigateBack(), 1500)
    } catch (e) {}
  }
})
