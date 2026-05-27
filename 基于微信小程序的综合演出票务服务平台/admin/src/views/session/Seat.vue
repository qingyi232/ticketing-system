<template>
  <!-- 座位管理 -->
  <div class="page-container">
    <!-- 筛选栏 -->
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="关联活动">
          <el-select v-model="searchForm.activityId" placeholder="请选择活动" clearable filterable style="width: 200px" @change="onActivityChange">
            <el-option v-for="act in activityList" :key="act.id" :label="act.name" :value="act.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="关联场次">
          <el-select v-model="searchForm.sessionId" placeholder="请选择场次" clearable filterable style="width: 200px" @change="loadSeats">
            <el-option v-for="s in sessionList" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
      </el-form>
    </div>

    <!-- 批量生成区域 -->
    <div class="table-card" v-if="searchForm.sessionId">
      <div class="table-header">
        <h3>批量生成座位</h3>
      </div>
      <el-form :model="batchForm" class="batch-form" label-width="90px">
        <el-row :gutter="16">
          <el-col :span="6">
            <el-form-item label="区域名称">
              <el-input v-model="batchForm.area" placeholder="如：A区" />
            </el-form-item>
          </el-col>
          <el-col :span="4">
            <el-form-item label="总排数">
              <el-input-number v-model="batchForm.rowCount" :min="1" :max="50" style="width:100%" />
            </el-form-item>
          </el-col>
          <el-col :span="4">
            <el-form-item label="每排座位">
              <el-input-number v-model="batchForm.colCount" :min="1" :max="50" style="width:100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <div style="margin-bottom:12px;font-weight:600;color:#333">按行范围分配票种（不同票价不同颜色）</div>
        <div v-for="(rule, idx) in batchForm.ticketRules" :key="idx" style="display:flex;gap:12px;align-items:center;margin-bottom:8px">
          <span style="white-space:nowrap">第</span>
          <el-input-number v-model="rule.fromRow" :min="1" :max="batchForm.rowCount" size="small" style="width:80px" />
          <span>~</span>
          <el-input-number v-model="rule.toRow" :min="rule.fromRow" :max="batchForm.rowCount" size="small" style="width:80px" />
          <span style="white-space:nowrap">排 →</span>
          <el-select v-model="rule.ticketTypeId" placeholder="选择票种" size="small" style="width:200px">
            <el-option v-for="t in ticketTypeList" :key="t.id" :label="`${t.name} (¥${t.price})`" :value="t.id" />
          </el-select>
          <el-button v-if="batchForm.ticketRules.length > 1" type="danger" size="small" text @click="batchForm.ticketRules.splice(idx,1)">删除</el-button>
        </div>
        <el-button size="small" @click="addTicketRule" style="margin-bottom:12px">+ 添加票种行范围</el-button>
        <div style="display:flex;gap:12px">
          <el-button type="primary" @click="handleBatchAdd">生成座位</el-button>
          <el-popconfirm title="确定清空该场次所有座位吗？" @confirm="handleClearAll">
            <template #reference>
              <el-button type="danger">清空所有座位</el-button>
            </template>
          </el-popconfirm>
        </div>
      </el-form>
    </div>

    <!-- 座位图预览 -->
    <div class="table-card seat-panel" v-if="searchForm.sessionId">
      <!-- 顶部统计 -->
      <div class="seat-stats-bar">
        <div class="stat-item">
          <span class="stat-label">总座位数</span>
          <span class="stat-value">{{ totalStats.total }}</span>
        </div>
        <div class="stat-item">
          <span class="stat-label">可选座位</span>
          <span class="stat-value available">{{ totalStats.available }}</span>
        </div>
        <div class="stat-item">
          <span class="stat-label">已售出</span>
          <span class="stat-value sold">{{ totalStats.sold }}</span>
        </div>
        <div class="stat-item">
          <span class="stat-label">已锁定</span>
          <span class="stat-value locked">{{ totalStats.locked }}</span>
        </div>
      </div>

      <div class="seat-layout">
        <!-- 左侧区域列表 -->
        <div class="area-sidebar">
          <div class="sidebar-title">分区列表</div>
          <div
            v-for="areaData in seatMap"
            :key="areaData.area"
            class="area-item"
            :class="{ active: currentArea === areaData.area }"
            @click="currentArea = areaData.area"
          >
            <span class="area-name">{{ areaData.area }}</span>
            <span class="area-count">{{ areaData.total }}个座位</span>
          </div>
          <div v-if="seatMap.length === 0" class="empty-sidebar">暂无分区</div>
        </div>

        <!-- 右侧座位图 -->
        <div class="seat-main">
          <div class="table-header">
            <h3>{{ currentAreaData ? currentAreaData.area + ' 座位图' : '座位图预览' }}</h3>
            <div class="legend">
              <span class="legend-item"><span class="dot available"></span>可选</span>
              <span class="legend-item"><span class="dot sold"></span>已售</span>
              <span class="legend-item"><span class="dot locked"></span>锁定</span>
              <span v-for="(tt, idx) in ticketTypeList" :key="tt.id" class="legend-item">
                <span class="dot" :style="{ backgroundColor: ticketColors[idx % ticketColors.length], borderColor: ticketColors[idx % ticketColors.length] }"></span>
                <span>{{ tt.name }} ¥{{ tt.price }}</span>
              </span>
            </div>
          </div>

          <div v-if="seatMap.length === 0" class="empty-tip">
            暂无座位数据，请先批量生成座位
          </div>

          <template v-if="currentAreaData">
            <div class="area-detail-header">
              <span>{{ currentAreaData.area }} 分区详情</span>
              <span class="area-stat">
                共 {{ currentAreaData.total }} 座 / 可选 {{ currentAreaData.available }} / 已售 {{ currentAreaData.sold }}
              </span>
            </div>
            <div class="stage-label">{{ currentAreaData.area }} 舞台/正前方</div>
            <div class="seat-grid">
              <div class="seat-row" v-for="row in currentAreaData.rows" :key="row.rowNum">
                <span class="row-label">{{ row.rowNum }}排</span>
                <div class="seat-cells">
                  <el-tooltip
                    v-for="seat in row.seats"
                    :key="seat.id"
                    :content="`${currentAreaData.area} ${seat.rowNum}排${seat.seatNum}座 | ${seat.ticketTypeName || '未关联票种'} | ${statusText(seat.status)}`"
                    placement="top"
                  >
                    <div
                      class="seat-cell"
                      :class="statusClass(seat.status)"
                      :style="seat.status === 0 ? seatColorStyle(seat.ticketTypeId) : {}"
                    >
                      {{ seat.seatNum }}
                    </div>
                  </el-tooltip>
                </div>
              </div>
            </div>

            <!-- 当前区域统计 -->
            <div class="area-bottom-stats">
              <div class="stat-box">
                <span class="stat-box-label">总座位</span>
                <span class="stat-box-val">{{ currentAreaData.total }}</span>
              </div>
              <div class="stat-box">
                <span class="stat-box-label">可选座位</span>
                <span class="stat-box-val available">{{ currentAreaData.available }}</span>
              </div>
              <div class="stat-box">
                <span class="stat-box-label">已售出</span>
                <span class="stat-box-val sold">{{ currentAreaData.sold }}</span>
              </div>
              <div class="stat-box">
                <span class="stat-box-label">已锁定</span>
                <span class="stat-box-val locked">{{ currentAreaData.locked || 0 }}</span>
              </div>
            </div>
          </template>
        </div>
      </div>
    </div>

    <div class="table-card" v-if="!searchForm.sessionId">
      <div class="empty-tip">请先选择活动和场次</div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getSeatsBySession, batchAddSeats, deleteSeatsBySession } from '@/api/seat'
import { getActivityList } from '@/api/activity'
import { getSessionsByActivity } from '@/api/session'
import { getTicketsBySession } from '@/api/ticket'
import { ElMessage } from 'element-plus'

const activityList = ref([])
const sessionList = ref([])
const ticketTypeList = ref([])
const seatList = ref([])
const seatMap = ref([])
const currentArea = ref('')

const ticketColors = ['#e6f7ff', '#fff0f6', '#f6ffed', '#fff7e6', '#f0f5ff', '#fcf4e8']
const ticketBorderColors = ['#91d5ff', '#ffadd2', '#b7eb8f', '#ffd591', '#adc6ff', '#ffd8a8']

function seatColorStyle(ticketTypeId) {
  if (!ticketTypeId) return {}
  const idx = ticketTypeList.value.findIndex(t => t.id === ticketTypeId)
  if (idx < 0) return {}
  return {
    backgroundColor: ticketColors[idx % ticketColors.length],
    borderColor: ticketBorderColors[idx % ticketBorderColors.length]
  }
}

const currentAreaData = computed(() => {
  if (!currentArea.value) return seatMap.value[0] || null
  return seatMap.value.find(a => a.area === currentArea.value) || null
})

const totalStats = computed(() => {
  let total = 0, available = 0, sold = 0, locked = 0
  seatMap.value.forEach(a => {
    total += a.total
    available += a.available
    sold += a.sold
    locked += a.locked || 0
  })
  return { total, available, sold, locked }
})

const searchForm = ref({
  activityId: null,
  sessionId: null
})

const batchForm = ref({
  area: 'A区',
  rowCount: 10,
  colCount: 20,
  ticketTypeId: null,
  ticketRules: [{ fromRow: 1, toRow: 3, ticketTypeId: null }, { fromRow: 4, toRow: 10, ticketTypeId: null }]
})

function addTicketRule() {
  const lastTo = batchForm.value.ticketRules.length > 0
    ? batchForm.value.ticketRules[batchForm.value.ticketRules.length - 1].toRow + 1
    : 1
  batchForm.value.ticketRules.push({
    fromRow: lastTo,
    toRow: Math.min(lastTo + 2, batchForm.value.rowCount),
    ticketTypeId: null
  })
}

function statusText(status) {
  if (status === 0) return '可选'
  if (status === 1) return '已锁定'
  if (status === 2) return '已售'
  return '未知'
}

function statusClass(status) {
  if (status === 0) return 'available'
  if (status === 1) return 'locked'
  if (status === 2) return 'sold'
  return ''
}

function buildSeatMap(seats) {
  const areaMap = {}
  seats.forEach(seat => {
    const area = seat.area || '默认区域'
    if (!areaMap[area]) {
      areaMap[area] = { area, rowMap: {}, total: 0, available: 0, sold: 0, locked: 0 }
    }
    const ad = areaMap[area]
    ad.total++
    if (seat.status === 0) ad.available++
    if (seat.status === 1) ad.locked++
    if (seat.status === 2) ad.sold++

    if (!ad.rowMap[seat.rowNum]) {
      ad.rowMap[seat.rowNum] = { rowNum: seat.rowNum, seats: [] }
    }
    ad.rowMap[seat.rowNum].seats.push(seat)
  })

  const result = Object.values(areaMap).map(ad => ({
    ...ad,
    rows: Object.values(ad.rowMap).sort((a, b) => Number(a.rowNum) - Number(b.rowNum))
  }))
  if (result.length > 0 && !currentArea.value) {
    currentArea.value = result[0].area
  }
  return result
}

async function loadActivities() {
  try {
    const res = await getActivityList({ pageNum: 1, pageSize: 200 })
    activityList.value = res.data?.list || res.data?.records || res.data || []
  } catch (e) {}
}

async function onActivityChange(activityId) {
  searchForm.value.sessionId = null
  sessionList.value = []
  ticketTypeList.value = []
  seatList.value = []
  seatMap.value = []
  if (!activityId) return
  try {
    const res = await getSessionsByActivity(activityId)
    sessionList.value = res.data || []
  } catch (e) {}
}

async function loadSeats() {
  const sessionId = searchForm.value.sessionId
  if (!sessionId) {
    seatList.value = []
    seatMap.value = []
    return
  }
  try {
    const res = await getSeatsBySession(sessionId)
    seatList.value = res.data || []
    seatMap.value = buildSeatMap(seatList.value)
  } catch (e) {}

  try {
    const res = await getTicketsBySession(sessionId)
    ticketTypeList.value = res.data || []
  } catch (e) {}
}

async function handleBatchAdd() {
  const { area, rowCount, colCount, ticketRules } = batchForm.value
  if (!area || !area.trim()) {
    ElMessage.warning('请输入区域名称')
    return
  }
  if (!searchForm.value.sessionId) {
    ElMessage.warning('请先选择场次')
    return
  }

  const hasRules = ticketRules.some(r => r.ticketTypeId)
  if (hasRules) {
    let success = true
    for (const rule of ticketRules) {
      if (!rule.ticketTypeId) continue
      try {
        await batchAddSeats({
          sessionId: searchForm.value.sessionId,
          area: area.trim(),
          rowCount: rule.toRow - rule.fromRow + 1,
          colCount,
          ticketTypeId: rule.ticketTypeId,
          startRow: rule.fromRow
        })
      } catch (e) { success = false }
    }
    if (success) ElMessage.success(`已按票种分配生成 ${area} 的座位`)
  } else {
    try {
      await batchAddSeats({
        sessionId: searchForm.value.sessionId,
        area: area.trim(),
        rowCount,
        colCount,
        ticketTypeId: null
      })
      ElMessage.success(`已生成 ${area} ${rowCount}排×${colCount}座 共${rowCount * colCount}个座位`)
    } catch (e) {}
  }
  loadSeats()
}

async function handleClearAll() {
  if (!searchForm.value.sessionId) return
  try {
    await deleteSeatsBySession(searchForm.value.sessionId)
    ElMessage.success('已清空所有座位')
    loadSeats()
  } catch (e) {}
}

onMounted(() => {
  loadActivities()
})
</script>

<style scoped>
.batch-form {
  padding: 0 0 10px 0;
}

/* 统计条 */
.seat-stats-bar {
  display: flex;
  gap: 24px;
  padding: 16px 20px;
  background: #fafafa;
  border-radius: 6px;
  margin-bottom: 16px;
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-label {
  font-size: 12px;
  color: #999;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  color: #333;
}

.stat-value.available { color: #1890ff; }
.stat-value.sold { color: #f0f0f0; color: #999; }
.stat-value.locked { color: #faad14; }

/* 左右布局 */
.seat-layout {
  display: flex;
  gap: 16px;
  min-height: 400px;
}

.area-sidebar {
  width: 180px;
  flex-shrink: 0;
  border-right: 1px solid #f0f0f0;
  padding-right: 16px;
}

.sidebar-title {
  font-size: 14px;
  font-weight: 600;
  color: #333;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid #eee;
}

.area-item {
  padding: 10px 12px;
  margin-bottom: 4px;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.area-item:hover {
  background-color: #f0f7ff;
}

.area-item.active {
  background-color: #e6f7ff;
  border-left: 3px solid #1890ff;
}

.area-item .area-name {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.area-item .area-count {
  font-size: 12px;
  color: #999;
}

.seat-main {
  flex: 1;
  overflow-x: auto;
}

.area-detail-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: #fafafa;
  border-radius: 4px;
  margin-bottom: 12px;
  font-weight: 600;
  color: #333;
}

.area-bottom-stats {
  display: flex;
  gap: 32px;
  margin-top: 20px;
  padding: 16px;
  background: #fafafa;
  border-radius: 6px;
}

.stat-box {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-box-label {
  font-size: 12px;
  color: #999;
}

.stat-box-val {
  font-size: 20px;
  font-weight: 700;
  color: #333;
}

.stat-box-val.available { color: #1890ff; }
.stat-box-val.sold { color: #999; }
.stat-box-val.locked { color: #faad14; }

.empty-sidebar {
  text-align: center;
  padding: 20px 0;
  color: #ccc;
  font-size: 13px;
}

.legend {
  display: flex;
  gap: 16px;
  font-size: 13px;
  color: #666;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 4px;
}

.dot {
  display: inline-block;
  width: 12px;
  height: 12px;
  border-radius: 2px;
}

.dot.available {
  background-color: #e6f7ff;
  border: 1px solid #91d5ff;
}

.dot.sold {
  background-color: #f0f0f0;
  border: 1px solid #d9d9d9;
}

.dot.locked {
  background-color: #fff7e6;
  border: 1px solid #ffd591;
}

.empty-tip {
  text-align: center;
  padding: 60px 0;
  color: #999;
  font-size: 14px;
}

.area-block {
  margin-bottom: 30px;
}

.area-title {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 15px;
  font-weight: 600;
  color: #333;
  margin-bottom: 10px;
  padding: 8px 12px;
  background-color: #fafafa;
  border-radius: 4px;
}

.area-stat {
  font-size: 12px;
  font-weight: 400;
  color: #999;
}

.stage-label {
  text-align: center;
  margin: 8px 0 16px 40px;
  padding: 6px 0;
  background: linear-gradient(135deg, #e8e8e8, #f5f5f5);
  border-radius: 4px;
  font-size: 12px;
  color: #999;
  letter-spacing: 8px;
}

.seat-grid {
  overflow-x: auto;
}

.seat-row {
  display: flex;
  align-items: center;
  margin-bottom: 4px;
}

.row-label {
  width: 40px;
  flex-shrink: 0;
  text-align: right;
  padding-right: 8px;
  font-size: 11px;
  color: #999;
}

.seat-cells {
  display: flex;
  gap: 3px;
}

.seat-cell {
  width: 28px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  border-radius: 3px;
  cursor: default;
  user-select: none;
  transition: all 0.15s;
}

.seat-cell.available {
  background-color: #e6f7ff;
  border: 1px solid #91d5ff;
  color: #1890ff;
}

.seat-cell.sold {
  background-color: #f0f0f0;
  border: 1px solid #d9d9d9;
  color: #bbb;
}

.seat-cell.locked {
  background-color: #fff7e6;
  border: 1px solid #ffd591;
  color: #d48806;
}
</style>
