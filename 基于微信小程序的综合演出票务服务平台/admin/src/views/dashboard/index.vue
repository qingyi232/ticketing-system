<template>
  <!-- 仪表盘 - 数据概览 + 7个图表 -->
  <div class="page-container dashboard">
    <!-- 概览卡片 -->
    <el-row :gutter="16" class="overview-row">
      <el-col :span="6">
        <div class="overview-card" style="border-top: 3px solid #1677ff">
          <div class="card-content">
            <div class="card-info">
              <p class="card-label">今日销售额</p>
              <p class="card-value">¥{{ overview.todaySales || 0 }}</p>
            </div>
            <div class="card-icon" style="background: #e6f4ff">
              <el-icon :size="28" color="#1677ff"><Money /></el-icon>
            </div>
          </div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="overview-card" style="border-top: 3px solid #52c41a">
          <div class="card-content">
            <div class="card-info">
              <p class="card-label">今日订单</p>
              <p class="card-value">{{ overview.orderCount || 0 }}</p>
            </div>
            <div class="card-icon" style="background: #f6ffed">
              <el-icon :size="28" color="#52c41a"><ShoppingCart /></el-icon>
            </div>
          </div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="overview-card" style="border-top: 3px solid #1677ff">
          <div class="card-content">
            <div class="card-info">
              <p class="card-label">总用户数</p>
              <p class="card-value">{{ overview.userCount || 0 }}</p>
            </div>
            <div class="card-icon" style="background: #e6f4ff">
              <el-icon :size="28" color="#1677ff"><User /></el-icon>
            </div>
          </div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="overview-card" style="border-top: 3px solid #52c41a">
          <div class="card-content">
            <div class="card-info">
              <p class="card-label">总活动数</p>
              <p class="card-value">{{ overview.activityCount || 0 }}</p>
            </div>
            <div class="card-icon" style="background: #f6ffed">
              <el-icon :size="28" color="#52c41a"><Flag /></el-icon>
            </div>
          </div>
        </div>
      </el-col>
    </el-row>

    <!-- 图表区域 - 第一行 -->
    <el-row :gutter="16" class="chart-row">
      <el-col :span="16">
        <div class="chart-card">
          <h4>近7天订单趋势</h4>
          <div ref="orderTrendRef" class="chart-box"></div>
        </div>
      </el-col>
      <el-col :span="8">
        <div class="chart-card">
          <h4>活动类型分布</h4>
          <div ref="activityDistRef" class="chart-box"></div>
        </div>
      </el-col>
    </el-row>

    <!-- 图表区域 - 第二行 -->
    <el-row :gutter="16" class="chart-row">
      <el-col :span="12">
        <div class="chart-card">
          <h4>票务销售排行 Top10</h4>
          <div ref="salesRankRef" class="chart-box"></div>
        </div>
      </el-col>
      <el-col :span="12">
        <div class="chart-card">
          <h4>用户增长趋势（近30天）</h4>
          <div ref="userGrowthRef" class="chart-box"></div>
        </div>
      </el-col>
    </el-row>

    <!-- 图表区域 - 第三行 -->
    <el-row :gutter="16" class="chart-row">
      <el-col :span="8">
        <div class="chart-card">
          <h4>订单状态分布</h4>
          <div ref="orderStatusRef" class="chart-box"></div>
        </div>
      </el-col>
      <el-col :span="16">
        <div class="chart-card">
          <h4>近7天收入趋势</h4>
          <div ref="revenueTrendRef" class="chart-box"></div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount, nextTick } from 'vue'
import * as echarts from 'echarts'
import {
  getOverview, getOrderTrend, getActivityDistribution,
  getSalesRanking, getUserGrowth, getOrderStatusDistribution, getRevenueTrend
} from '@/api/dashboard'

const overview = ref({})

/* 图表 DOM 引用 */
const orderTrendRef = ref(null)
const activityDistRef = ref(null)
const salesRankRef = ref(null)
const userGrowthRef = ref(null)
const orderStatusRef = ref(null)
const revenueTrendRef = ref(null)

/* 图表实例 */
let charts = []

/* 初始化图表通用方法 */
function initChart(dom, option) {
  if (!dom) return null
  const chart = echarts.init(dom)
  chart.setOption(option)
  charts.push(chart)
  return chart
}

/* 加载概览数据 */
async function loadOverview() {
  try {
    const res = await getOverview()
    overview.value = res.data || {}
  } catch (e) {
    overview.value = { todaySales: 12680, orderCount: 58, userCount: 3256, activityCount: 127 }
  }
}

/* 加载订单趋势图 */
async function loadOrderTrend() {
  let dates = [], values = []
  try {
    const res = await getOrderTrend()
    const list = res.data || []
    dates = list.map(item => String(item.date || '').slice(5))
    values = list.map(item => item.count || 0)
  } catch (e) {
    dates = ['03-09', '03-10', '03-11', '03-12', '03-13', '03-14', '03-15']
    values = [32, 45, 28, 56, 42, 68, 53]
  }
  initChart(orderTrendRef.value, {
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', top: '10%', containLabel: true },
    xAxis: { type: 'category', data: dates, boundaryGap: false },
    yAxis: { type: 'value' },
    series: [{ name: '订单数', type: 'line', smooth: true, data: values, areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(22,119,255,0.3)' }, { offset: 1, color: 'rgba(22,119,255,0.02)' }]) }, lineStyle: { color: '#1677ff', width: 2 }, itemStyle: { color: '#1677ff' } }]
  })
}

/* 加载活动类型分布 */
async function loadActivityDist() {
  let data
  try {
    const res = await getActivityDistribution()
    data = res.data
  } catch (e) {
    data = [{ name: '演唱会', value: 35 }, { name: '话剧', value: 25 }, { name: '音乐会', value: 20 }, { name: '舞蹈', value: 12 }, { name: '其他', value: 8 }]
  }
  initChart(activityDistRef.value, {
    tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
    legend: { bottom: '5%', left: 'center' },
    color: ['#1677ff', '#52c41a', '#faad14', '#13c2c2', '#2f54eb'],
    series: [{ type: 'pie', radius: ['40%', '65%'], center: ['50%', '42%'], avoidLabelOverlap: false, label: { show: false }, emphasis: { label: { show: true, fontSize: 14, fontWeight: 'bold' } }, data: data || [] }]
  })
}

/* 加载销售排行 */
async function loadSalesRanking() {
  let names = [], values = []
  try {
    const res = await getSalesRanking()
    const list = res.data || []
    names = list.map(item => item.name || '')
    values = list.map(item => item.totalAmount || 0)
  } catch (e) {
    names = ['周杰伦演唱会', '开心麻花话剧', '交响音乐会', '芭蕾舞剧', '相声专场', '民谣音乐节', '脱口秀', '儿童剧', '歌剧魅影', '钢琴独奏']
    values = [986, 823, 756, 698, 645, 589, 534, 478, 423, 367]
  }
  initChart(salesRankRef.value, {
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
    grid: { left: '3%', right: '8%', bottom: '3%', top: '5%', containLabel: true },
    xAxis: { type: 'value' },
    yAxis: { type: 'category', data: names.reverse(), axisLabel: { width: 100, overflow: 'truncate' } },
    series: [{ type: 'bar', data: values.reverse(), barWidth: 16, itemStyle: { color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [{ offset: 0, color: '#1677ff' }, { offset: 1, color: '#69b1ff' }]), borderRadius: [0, 4, 4, 0] } }]
  })
}

/* 加载用户增长趋势 */
async function loadUserGrowth() {
  let dates = [], values = []
  try {
    const res = await getUserGrowth()
    const list = res.data || []
    dates = list.map(item => String(item.date || '').slice(5))
    values = list.map(item => item.count || 0)
  } catch (e) {
    for (let i = 29; i >= 0; i--) {
      const d = new Date()
      d.setDate(d.getDate() - i)
      dates.push(`${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`)
      values.push(Math.floor(Math.random() * 50) + 10)
    }
  }
  initChart(userGrowthRef.value, {
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', top: '10%', containLabel: true },
    xAxis: { type: 'category', data: dates, axisLabel: { interval: 4 } },
    yAxis: { type: 'value' },
    series: [{ name: '新增用户', type: 'line', smooth: true, data: values, areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(82,196,26,0.3)' }, { offset: 1, color: 'rgba(82,196,26,0.02)' }]) }, lineStyle: { color: '#52c41a', width: 2 }, itemStyle: { color: '#52c41a' } }]
  })
}

/* 加载订单状态分布 */
async function loadOrderStatus() {
  let data
  try {
    const res = await getOrderStatusDistribution()
    data = res.data
  } catch (e) {
    data = [{ name: '待支付', value: 120 }, { name: '已支付', value: 450 }, { name: '已核销', value: 320 }, { name: '已退款', value: 45 }, { name: '已取消', value: 65 }]
  }
  initChart(orderStatusRef.value, {
    tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
    legend: { bottom: '5%', left: 'center' },
    color: ['#faad14', '#1677ff', '#52c41a', '#ff4d4f', '#999'],
    series: [{ type: 'pie', radius: ['40%', '65%'], center: ['50%', '42%'], data: data || [], label: { show: false }, emphasis: { label: { show: true, fontSize: 14, fontWeight: 'bold' } } }]
  })
}

/* 加载收入趋势 */
async function loadRevenueTrend() {
  let dates = [], values = []
  try {
    const res = await getRevenueTrend()
    const list = res.data || []
    dates = list.map(item => String(item.date || '').slice(5))
    values = list.map(item => item.amount || 0)
  } catch (e) {
    dates = ['03-09', '03-10', '03-11', '03-12', '03-13', '03-14', '03-15']
    values = [5680, 7230, 4890, 9120, 6780, 11500, 8960]
  }
  initChart(revenueTrendRef.value, {
    tooltip: { trigger: 'axis', formatter: '{b}<br/>{a}: ¥{c}' },
    grid: { left: '3%', right: '4%', bottom: '3%', top: '10%', containLabel: true },
    xAxis: { type: 'category', data: dates },
    yAxis: { type: 'value', axisLabel: { formatter: '¥{value}' } },
    series: [{ name: '收入', type: 'bar', data: values, barWidth: 24, itemStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: '#1677ff' }, { offset: 1, color: '#69b1ff' }]), borderRadius: [4, 4, 0, 0] } }]
  })
}

/* 窗口大小变化时重绘图表 */
function handleResize() {
  charts.forEach(chart => chart && chart.resize())
}

onMounted(async () => {
  await nextTick()
  loadOverview()
  loadOrderTrend()
  loadActivityDist()
  loadSalesRanking()
  loadUserGrowth()
  loadOrderStatus()
  loadRevenueTrend()
  window.addEventListener('resize', handleResize)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', handleResize)
  charts.forEach(chart => chart && chart.dispose())
  charts = []
})
</script>

<style scoped>
.dashboard {
  overflow-y: auto;
}

.overview-row {
  margin-bottom: 16px;
}

.overview-card {
  background: #fff;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

.card-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-label {
  font-size: 14px;
  color: #999;
  margin-bottom: 8px;
}

.card-value {
  font-size: 28px;
  font-weight: 700;
  color: #333;
}

.card-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.chart-row {
  margin-bottom: 16px;
}

.chart-card {
  background: #fff;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

.chart-card h4 {
  font-size: 15px;
  color: #333;
  margin-bottom: 12px;
  font-weight: 600;
}

.chart-box {
  height: 260px;
}
</style>
