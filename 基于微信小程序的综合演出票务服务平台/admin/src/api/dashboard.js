/* 仪表盘数据接口 */
import request from '@/utils/request'

/* 获取概览数据 */
export function getOverview() {
  return request({ url: '/dashboard/overview', method: 'get' })
}

/* 获取订单数量趋势 */
export function getOrderTrend() {
  return request({ url: '/dashboard/orderCountTrend', method: 'get' })
}

/* 获取活动类型分布 */
export function getActivityDistribution() {
  return request({ url: '/dashboard/activityTypeDistribution', method: 'get' })
}

/* 获取销售排行 */
export function getSalesRanking() {
  return request({ url: '/dashboard/salesRanking', method: 'get' })
}

/* 获取用户增长趋势 */
export function getUserGrowth() {
  return request({ url: '/dashboard/userGrowthTrend', method: 'get' })
}

/* 获取订单状态分布 */
export function getOrderStatusDistribution() {
  return request({ url: '/dashboard/orderStatusDistribution', method: 'get' })
}

/* 获取收入趋势 */
export function getRevenueTrend() {
  return request({ url: '/dashboard/revenueTrend', method: 'get' })
}
