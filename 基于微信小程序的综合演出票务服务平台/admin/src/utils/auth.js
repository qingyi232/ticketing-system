/* Token 管理工具 - 使用 js-cookie 存储 token */
import Cookies from 'js-cookie'

const TOKEN_KEY = 'admin_token'

/* 获取 token */
export function getToken() {
  return Cookies.get(TOKEN_KEY)
}

/* 设置 token */
export function setToken(token) {
  return Cookies.set(TOKEN_KEY, token, { expires: 7 })
}

/* 移除 token */
export function removeToken() {
  return Cookies.remove(TOKEN_KEY)
}
