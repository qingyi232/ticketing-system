/**
 * 认证工具
 * Token存储、获取、登录状态检查
 */

/**
 * 获取Token
 * @returns {string} token字符串
 */
function getToken() {
  return wx.getStorageSync('token') || ''
}

/**
 * 设置Token
 * @param {string} token - token字符串
 */
function setToken(token) {
  wx.setStorageSync('token', token)
}

/**
 * 移除Token
 */
function removeToken() {
  wx.removeStorageSync('token')
}

/**
 * 获取用户信息
 * @returns {Object|null} 用户信息对象
 */
function getUserInfo() {
  return wx.getStorageSync('userInfo') || null
}

/**
 * 设置用户信息
 * @param {Object} userInfo - 用户信息对象
 */
function setUserInfo(userInfo) {
  wx.setStorageSync('userInfo', userInfo)
}

/**
 * 移除用户信息
 */
function removeUserInfo() {
  wx.removeStorageSync('userInfo')
}

/**
 * 检查是否已登录
 * @returns {boolean} 是否已登录
 */
function isLogin() {
  return !!getToken()
}

/**
 * 检查登录状态，未登录则跳转登录页
 * @returns {boolean} 是否已登录
 */
function checkLogin() {
  if (!isLogin()) {
    wx.navigateTo({ url: '/pages/login/index' })
    return false
  }
  return true
}

/**
 * 清除所有登录信息
 */
function clearAuth() {
  removeToken()
  removeUserInfo()
  const app = getApp()
  if (app) {
    app.globalData.isLogin = false
    app.globalData.token = ''
    app.globalData.userInfo = null
  }
}

module.exports = {
  getToken,
  setToken,
  removeToken,
  getUserInfo,
  setUserInfo,
  removeUserInfo,
  isLogin,
  checkLogin,
  clearAuth
}
