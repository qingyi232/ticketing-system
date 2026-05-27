/**
 * 活动卡片组件
 * 用于活动列表中展示单个活动信息
 */
Component({
  properties: {
    // 活动数据对象
    activity: {
      type: Object,
      value: {}
    }
  },

  methods: {
    /** 点击卡片跳转到活动详情 */
    onCardTap() {
      const id = this.data.activity.id
      if (id) {
        wx.navigateTo({
          url: `/pages/activity/detail?id=${id}`
        })
      }
    }
  }
})
