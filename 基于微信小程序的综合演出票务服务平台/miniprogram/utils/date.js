/**
 * 日期时间格式化工具
 */

/**
 * 格式化日期时间 YYYY-MM-DD HH:mm:ss
 * @param {string|number|Date} dateStr - 日期字符串/时间戳/Date对象
 * @returns {string} 格式化后的日期时间
 */
function formatDateTime(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  if (isNaN(date.getTime())) return ''
  const y = date.getFullYear()
  const m = padZero(date.getMonth() + 1)
  const d = padZero(date.getDate())
  const h = padZero(date.getHours())
  const min = padZero(date.getMinutes())
  const s = padZero(date.getSeconds())
  return `${y}-${m}-${d} ${h}:${min}:${s}`
}

/**
 * 格式化日期 YYYY-MM-DD
 * @param {string|number|Date} dateStr - 日期字符串/时间戳/Date对象
 * @returns {string} 格式化后的日期
 */
function formatDate(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  if (isNaN(date.getTime())) return ''
  const y = date.getFullYear()
  const m = padZero(date.getMonth() + 1)
  const d = padZero(date.getDate())
  return `${y}-${m}-${d}`
}

/**
 * 格式化时间 HH:mm
 * @param {string|number|Date} dateStr - 日期字符串/时间戳/Date对象
 * @returns {string} 格式化后的时间
 */
function formatTime(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  if (isNaN(date.getTime())) return ''
  const h = padZero(date.getHours())
  const min = padZero(date.getMinutes())
  return `${h}:${min}`
}

/**
 * 格式化为中文日期 M月D日 周X
 * @param {string|number|Date} dateStr - 日期字符串/时间戳/Date对象
 * @returns {string} 中文格式日期
 */
function formatChineseDate(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  if (isNaN(date.getTime())) return ''
  const weeks = ['日', '一', '二', '三', '四', '五', '六']
  const m = date.getMonth() + 1
  const d = date.getDate()
  const w = weeks[date.getDay()]
  return `${m}月${d}日 周${w}`
}

/**
 * 获取相对时间描述
 * @param {string|number|Date} dateStr - 日期字符串/时间戳/Date对象
 * @returns {string} 相对时间描述（如：刚刚、5分钟前、2小时前）
 */
function getRelativeTime(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  if (isNaN(date.getTime())) return ''

  const now = Date.now()
  const diff = now - date.getTime()
  const minute = 60 * 1000
  const hour = 60 * minute
  const day = 24 * hour

  if (diff < minute) return '刚刚'
  if (diff < hour) return Math.floor(diff / minute) + '分钟前'
  if (diff < day) return Math.floor(diff / hour) + '小时前'
  if (diff < 7 * day) return Math.floor(diff / day) + '天前'
  return formatDate(dateStr)
}

/**
 * 数字补零
 */
function padZero(num) {
  return num < 10 ? '0' + num : '' + num
}

module.exports = {
  formatDateTime,
  formatDate,
  formatTime,
  formatChineseDate,
  getRelativeTime
}
