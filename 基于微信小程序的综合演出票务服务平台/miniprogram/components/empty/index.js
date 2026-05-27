/**
 * 空状态组件
 */
Component({
  properties: {
    // 提示文字
    text: {
      type: String,
      value: '暂无数据'
    },
    // 是否显示按钮
    showBtn: {
      type: Boolean,
      value: false
    },
    // 按钮文字
    btnText: {
      type: String,
      value: '去看看'
    }
  },

  methods: {
    /** 按钮点击事件 */
    onBtnTap() {
      this.triggerEvent('btnclick')
    }
  }
})
