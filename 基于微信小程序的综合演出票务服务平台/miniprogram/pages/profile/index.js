/**
 * 个人信息页面
 * 头像修改、昵称编辑、性别选择
 */
const { put, uploadFile, fullImageUrl } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    avatar: '',
    avatarPath: '',
    nickname: '',
    phone: '',
    genderOptions: ['保密', '男', '女'],
    genderIndex: 0
  },

  onLoad() {
    const userInfo = auth.getUserInfo()
    if (userInfo) {
      const av = userInfo.avatar || ''
      this.setData({
        avatar: fullImageUrl(av),
        avatarPath: av,
        nickname: userInfo.nickname || userInfo.username || '',
        phone: userInfo.phone || '',
        genderIndex: userInfo.gender || 0
      })
    }
  },

  changeAvatar() {
    wx.chooseImage({
      count: 1,
      sizeType: ['compressed'],
      sourceType: ['album', 'camera'],
      success: async (res) => {
        const filePath = res.tempFilePaths[0]
        try {
          const uploadRes = await uploadFile(filePath)
          const serverPath = uploadRes.data
          this.setData({
            avatar: fullImageUrl(serverPath),
            avatarPath: serverPath
          })
          wx.showToast({ title: '头像上传成功', icon: 'success' })
        } catch (e) {
          // uploadFile 已处理错误提示
        }
      }
    })
  },

  onNicknameInput(e) {
    this.setData({ nickname: e.detail.value })
  },

  onGenderChange(e) {
    this.setData({ genderIndex: Number(e.detail.value) })
  },

  async saveProfile() {
    const { nickname, avatarPath, genderIndex } = this.data

    if (!nickname.trim()) {
      wx.showToast({ title: '请输入昵称', icon: 'none' })
      return
    }

    wx.showLoading({ title: '保存中...', mask: true })

    try {
      const userInfo = auth.getUserInfo() || {}

      await put('/wxUser/update', {
        id: userInfo.id,
        nickname,
        avatar: avatarPath,
        gender: genderIndex
      }, false)

      userInfo.nickname = nickname
      userInfo.avatar = fullImageUrl(avatarPath)
      userInfo.gender = genderIndex
      auth.setUserInfo(userInfo)

      const app = getApp()
      if (app.globalData.userInfo) {
        app.globalData.userInfo = userInfo
      }

      wx.hideLoading()
      wx.showToast({ title: '保存成功', icon: 'success' })
      setTimeout(() => wx.navigateBack(), 1500)
    } catch (e) {
      wx.hideLoading()
    }
  }
})
