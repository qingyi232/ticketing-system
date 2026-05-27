/**
 * HTTP请求封装工具
 * 基于wx.request封装，支持token自动携带、统一错误处理
 */

const BASE_URL = 'http://localhost:8086'

/**
 * 发起HTTP请求
 * @param {Object} options - 请求配置
 * @param {string} options.url - 请求路径（不含baseUrl）
 * @param {string} options.method - 请求方法，默认GET
 * @param {Object} options.data - 请求参数
 * @param {boolean} options.loading - 是否显示加载提示，默认true
 * @param {string} options.loadingText - 加载提示文字
 * @returns {Promise} 请求结果
 */
function request(options) {
  const {
    url,
    method = 'GET',
    data = {},
    loading = true,
    loadingText = '加载中...'
  } = options

  // 显示加载提示
  if (loading) {
    wx.showLoading({ title: loadingText, mask: true })
  }

  // 获取本地存储的token
  const token = wx.getStorageSync('token') || ''

  return new Promise((resolve, reject) => {
    wx.request({
      url: BASE_URL + url,
      method: method,
      data: data,
      header: {
        'Content-Type': 'application/json',
        'token': token
      },
      success(res) {
        if (loading) wx.hideLoading()

        if (res.statusCode === 200) {
          const result = res.data
          // 后端统一返回格式：{ code: 200, msg: '', data: {} }
          if (result.code === 200 || result.code === 0) {
            resolve(result)
          } else if (result.code === 401) {
            wx.removeStorageSync('token')
            wx.removeStorageSync('userInfo')
            const pages = getCurrentPages()
            const curPath = pages.length ? '/' + pages[pages.length - 1].route : ''
            if (curPath.indexOf('/login') === -1 && curPath.indexOf('/register') === -1) {
              wx.showToast({ title: '请重新登录', icon: 'none' })
              setTimeout(() => {
                wx.navigateTo({ url: '/pages/login/index' })
              }, 1500)
            }
            reject(result)
          } else {
            wx.showToast({ title: result.message || result.msg || '请求失败', icon: 'none' })
            reject(result)
          }
        } else {
          wx.showToast({ title: '网络请求失败', icon: 'none' })
          reject(res)
        }
      },
      fail(err) {
        if (loading) wx.hideLoading()
        wx.showToast({ title: '网络连接失败', icon: 'none' })
        reject(err)
      }
    })
  })
}

/**
 * GET请求
 */
function get(url, data = {}, loading = true) {
  return request({ url, method: 'GET', data, loading })
}

/**
 * POST请求
 */
function post(url, data = {}, loading = true) {
  return request({ url, method: 'POST', data, loading })
}

/**
 * PUT请求
 */
function put(url, data = {}, loading = true) {
  return request({ url, method: 'PUT', data, loading })
}

/**
 * DELETE请求
 */
function del(url, data = {}, loading = true) {
  return request({ url, method: 'DELETE', data, loading })
}

/**
 * 文件上传
 * @param {string} filePath - 本地文件路径
 * @returns {Promise} 上传结果
 */
function uploadFile(filePath) {
  wx.showLoading({ title: '上传中...', mask: true })
  const token = wx.getStorageSync('token') || ''

  return new Promise((resolve, reject) => {
    wx.uploadFile({
      url: BASE_URL + '/file/upload',
      filePath: filePath,
      name: 'file',
      header: { 'token': token },
      success(res) {
        wx.hideLoading()
        const data = JSON.parse(res.data)
        if (data.code === 200 || data.code === 0) {
          resolve(data)
        } else {
          wx.showToast({ title: data.msg || '上传失败', icon: 'none' })
          reject(data)
        }
      },
      fail(err) {
        wx.hideLoading()
        wx.showToast({ title: '上传失败', icon: 'none' })
        reject(err)
      }
    })
  })
}

/**
 * 处理图片路径，将 /files/xxx 的相对路径转为完整URL
 */
function fullImageUrl(path) {
  if (!path) return ''
  if (path.startsWith('http')) return path
  if (path.startsWith('/')) return BASE_URL + path
  return path
}

module.exports = {
  request,
  get,
  post,
  put,
  del,
  uploadFile,
  BASE_URL,
  fullImageUrl
}
