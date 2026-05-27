/**
 * 选座页面
 * 加载场次座位图，用户点击选座，最多6个
 */
const { get } = require('../../utils/request')
const auth = require('../../utils/auth')

Page({
  data: {
    orderData: {},
    seatMap: [],
    selectedSeats: [],
    totalPrice: '0.00',
    loading: true,
    ticketTypeLegend: [],
    _allSeats: {}
  },

  onLoad() {
    const orderData = wx.getStorageSync('orderConfirmData')
    if (!orderData || !orderData.sessionId) {
      wx.showToast({ title: '数据异常', icon: 'none' })
      setTimeout(() => wx.navigateBack(), 1500)
      return
    }
    this.setData({ orderData })
    this.loadSeats(orderData.sessionId)
    this._startPolling(orderData.sessionId)
  },

  onUnload() {
    this._stopPolling()
  },

  onHide() {
    this._stopPolling()
  },

  onShow() {
    const sid = this.data.orderData && this.data.orderData.sessionId
    if (sid && this.data.seatMap.length > 0) {
      this._startPolling(sid)
    }
  },

  _startPolling(sessionId) {
    this._stopPolling()
    this._pollTimer = setInterval(() => {
      this._refreshSeatStatus(sessionId)
    }, 5000)
  },

  _stopPolling() {
    if (this._pollTimer) {
      clearInterval(this._pollTimer)
      this._pollTimer = null
    }
  },

  async _refreshSeatStatus(sessionId) {
    try {
      const res = await get(`/seat/list/${sessionId}`, {}, false)
      const seats = res.data || []
      const statusMap = {}
      seats.forEach(s => { statusMap[s.id] = s.status })

      const seatMap = this.data.seatMap
      const selectedIds = new Set(this.data.selectedSeats.map(s => s.id))
      const updates = {}
      let removedSeats = []

      for (let ai = 0; ai < seatMap.length; ai++) {
        for (let ri = 0; ri < seatMap[ai].rows.length; ri++) {
          const rowSeats = seatMap[ai].rows[ri].seats
          for (let si = 0; si < rowSeats.length; si++) {
            const seat = rowSeats[si]
            const newStatus = statusMap[seat.id]
            if (newStatus !== undefined && newStatus !== seat.status) {
              updates[`seatMap[${ai}].rows[${ri}].seats[${si}].status`] = newStatus
              if (newStatus !== 0 && selectedIds.has(seat.id)) {
                removedSeats.push(seat)
                updates[`seatMap[${ai}].rows[${ri}].seats[${si}]._selected`] = false
              }
            }
          }
        }
      }

      if (Object.keys(updates).length > 0) {
        this.setData(updates)
        seats.forEach(s => {
          if (this._allSeats[s.id]) this._allSeats[s.id].status = s.status
        })
      }

      if (removedSeats.length > 0) {
        const newSelected = this.data.selectedSeats.filter(s => !removedSeats.find(r => r.id === s.id))
        this.setData({ selectedSeats: newSelected })
        this._calcPrice()
        wx.showToast({ title: '部分座位已被他人锁定', icon: 'none' })
      }
    } catch (e) {
      // 静默失败，不影响用户操作
    }
  },

  async loadSeats(sessionId) {
    this.setData({ loading: true })
    try {
      const res = await get(`/seat/list/${sessionId}`, {}, false)
      const seats = res.data || []

      const ticketColors = [
        { color: '#e6f7ff', borderColor: '#91d5ff' },
        { color: '#fff0f6', borderColor: '#ffadd2' },
        { color: '#f6ffed', borderColor: '#b7eb8f' },
        { color: '#fff7e6', borderColor: '#ffd591' },
        { color: '#f0f5ff', borderColor: '#adc6ff' },
      ]
      const ticketTypeMap = {}
      let colorIdx = 0
      seats.forEach(s => {
        if (s.ticketTypeId && !ticketTypeMap[s.ticketTypeId]) {
          ticketTypeMap[s.ticketTypeId] = {
            id: s.ticketTypeId,
            name: s.ticketTypeName || '票种',
            price: s.ticketPrice || 0,
            idx: colorIdx,
            ...ticketColors[colorIdx % ticketColors.length]
          }
          colorIdx++
        }
      })
      const ticketTypeLegend = Object.values(ticketTypeMap)

      const allSeats = {}
      const areaMap = {}
      seats.forEach(seat => {
        const ttInfo = ticketTypeMap[seat.ticketTypeId]
        allSeats[seat.id] = seat
        const area = seat.area || '默认区域'
        if (!areaMap[area]) {
          areaMap[area] = { area, rowMap: {} }
        }
        if (!areaMap[area].rowMap[seat.rowNum]) {
          areaMap[area].rowMap[seat.rowNum] = { rowNum: seat.rowNum, seats: [] }
        }
        areaMap[area].rowMap[seat.rowNum].seats.push({
          ...seat,
          _selected: false,
          ticketColorIdx: ttInfo ? ttInfo.idx : 0
        })
      })

      const seatMap = Object.values(areaMap).map(ad => ({
        area: ad.area,
        rows: Object.values(ad.rowMap).sort((a, b) => Number(a.rowNum) - Number(b.rowNum))
      }))

      this.setData({ seatMap, ticketTypeLegend, loading: false })
      this._allSeats = allSeats
    } catch (e) {
      this.setData({ loading: false })
    }
  },

  toggleSeat(e) {
    const seatId = e.currentTarget.dataset.seatId
    const seat = this._allSeats[seatId]
    if (!seat || seat.status !== 0) {
      const msg = seat && seat.status === 1 ? '该座位正被他人锁定' : '该座位已售出'
      wx.showToast({ title: msg, icon: 'none' })
      return
    }

    const selected = this.data.selectedSeats
    const idx = selected.findIndex(s => s.id === seatId)

    if (idx >= 0) {
      selected.splice(idx, 1)
      this._updateSeatSelected(seatId, false)
    } else {
      if (selected.length >= 6) {
        wx.showToast({ title: '最多选择6个座位', icon: 'none' })
        return
      }
      selected.push(seat)
      this._updateSeatSelected(seatId, true)
    }

    this.setData({ selectedSeats: selected })
    this._calcPrice()
  },

  removeSeat(e) {
    const seatId = e.currentTarget.dataset.seatId
    const selected = this.data.selectedSeats.filter(s => s.id !== seatId)
    this._updateSeatSelected(seatId, false)
    this.setData({ selectedSeats: selected })
    this._calcPrice()
  },

  _updateSeatSelected(seatId, isSelected) {
    const seatMap = this.data.seatMap
    for (let ai = 0; ai < seatMap.length; ai++) {
      for (let ri = 0; ri < seatMap[ai].rows.length; ri++) {
        const seats = seatMap[ai].rows[ri].seats
        for (let si = 0; si < seats.length; si++) {
          if (seats[si].id === seatId) {
            this.setData({
              [`seatMap[${ai}].rows[${ri}].seats[${si}]._selected`]: isSelected
            })
            return
          }
        }
      }
    }
  },

  _calcPrice() {
    const orderData = this.data.orderData
    let total = 0
    this.data.selectedSeats.forEach(seat => {
      const price = seat.ticketPrice || Number(orderData.ticketPrice) || 0
      total += price
    })
    this.setData({ totalPrice: total.toFixed(2) })
  },

  confirmSeat() {
    if (this.data.selectedSeats.length === 0) {
      wx.showToast({ title: '请先选择座位', icon: 'none' })
      return
    }

    const seatIds = this.data.selectedSeats.map(s => s.id).join(',')
    const seatInfo = this.data.selectedSeats.map(s =>
      `${s.area} ${s.rowNum}排${s.seatNum}座`
    ).join(', ')

    const orderData = this.data.orderData
    wx.setStorageSync('orderConfirmData', {
      ...orderData,
      seatIds,
      seatInfo,
      quantity: this.data.selectedSeats.length,
      totalPrice: this.data.totalPrice,
      hasSeat: true
    })

    wx.navigateTo({ url: '/pages/order/confirm' })
  }
})
