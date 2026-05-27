<template>
  <!-- 订单管理 -->
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="订单号">
          <el-input v-model="searchForm.orderNo" placeholder="请输入订单号" clearable style="width: 200px" />
        </el-form-item>
        <el-form-item label="订单状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态" clearable style="width: 200px">
            <el-option label="待支付" :value="0" />
            <el-option label="已支付" :value="1" />
            <el-option label="已核销" :value="2" />
            <el-option label="已退款" :value="3" />
            <el-option label="已取消" :value="4" />
            <el-option label="退款审核中" :value="5" />
          </el-select>
        </el-form-item>
        <el-form-item label="下单时间">
          <el-date-picker
            v-model="searchForm.dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            value-format="YYYY-MM-DD"
            style="width: 260px"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">
            <el-icon><Search /></el-icon>搜索
          </el-button>
          <el-button @click="handleReset">
            <el-icon><Refresh /></el-icon>重置
          </el-button>
        </el-form-item>
      </el-form>
    </div>
    <div class="table-card">
      <div class="table-header">
        <h3>订单列表</h3>
      </div>
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="orderNo" label="订单号" show-overflow-tooltip />
        <el-table-column prop="userNickname" label="用户" />
        <el-table-column prop="activityName" label="活动名称" show-overflow-tooltip />
        <el-table-column prop="ticketTypeName" label="票种" />
        <el-table-column prop="quantity" label="数量" />
        <el-table-column prop="totalAmount" label="总金额">
          <template #default="{ row }">
            <span style="color: #ff4d4f; font-weight: 600">¥{{ row.totalAmount }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag v-if="row.status === 0" type="warning">待支付</el-tag>
            <el-tag v-else-if="row.status === 1" type="primary">已支付</el-tag>
            <el-tag v-else-if="row.status === 2" type="success">已核销</el-tag>
            <el-tag v-else-if="row.status === 3" type="danger">已退款</el-tag>
            <el-tag v-else-if="row.status === 5" color="#fff7e6" style="color: #d46b08; border-color: #ffd591">退款审核中</el-tag>
            <el-tag v-else type="info">已取消</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="下单时间">
          <template #default="{ row }">{{ formatDateTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作" min-width="160">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleDetail(row)">详情</el-button>
            <el-popconfirm v-if="row.status === 1" title="确定核销该订单吗？" @confirm="handleVerify(row)">
              <template #reference>
                <el-button type="success" link>核销</el-button>
              </template>
            </el-popconfirm>
            <el-popconfirm v-if="row.status === 5" title="确定同意退款吗？退款后将原路返回" @confirm="handleApproveRefund(row)">
              <template #reference>
                <el-button type="warning" link>同意退款</el-button>
              </template>
            </el-popconfirm>
            <el-popconfirm v-if="row.status === 5" title="确定驳回该退款申请吗？" @confirm="handleRejectRefund(row)">
              <template #reference>
                <el-button type="danger" link>驳回</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrapper">
        <el-pagination
          v-model:current-page="pageNum"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50]"
          :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="loadData"
          @current-change="loadData"
        />
      </div>
    </div>

    <!-- 订单详情对话框 -->
    <el-dialog v-model="detailVisible" title="订单详情" width="650px">
      <el-descriptions :column="2" border>
        <el-descriptions-item label="订单号">{{ detail.orderNo }}</el-descriptions-item>
        <el-descriptions-item label="用户">{{ detail.userNickname }}</el-descriptions-item>
        <el-descriptions-item label="活动名称">{{ detail.activityName }}</el-descriptions-item>
        <el-descriptions-item label="场次">{{ detail.sessionName }}</el-descriptions-item>
        <el-descriptions-item label="票种">{{ detail.ticketTypeName }}</el-descriptions-item>
        <el-descriptions-item label="数量">{{ detail.quantity }}</el-descriptions-item>
        <el-descriptions-item label="单价">¥{{ detail.unitPrice }}</el-descriptions-item>
        <el-descriptions-item label="总金额">
          <span style="color: #ff4d4f; font-weight: 600">¥{{ detail.totalAmount }}</span>
        </el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag v-if="detail.status === 0" type="warning">待支付</el-tag>
          <el-tag v-else-if="detail.status === 1" type="primary">已支付</el-tag>
          <el-tag v-else-if="detail.status === 2" type="success">已核销</el-tag>
          <el-tag v-else-if="detail.status === 3" type="danger">已退款</el-tag>
          <el-tag v-else-if="detail.status === 5" color="#fff7e6" style="color: #d46b08; border-color: #ffd591">退款审核中</el-tag>
          <el-tag v-else type="info">已取消</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="支付时间">{{ formatDateTime(detail.payTime) }}</el-descriptions-item>
        <el-descriptions-item label="下单时间" :span="2">{{ formatDateTime(detail.createTime) }}</el-descriptions-item>
        <el-descriptions-item label="联系人" :span="1">{{ detail.contactName || '无' }}</el-descriptions-item>
        <el-descriptions-item label="联系电话" :span="1">{{ detail.contactPhone || '无' }}</el-descriptions-item>
        <el-descriptions-item v-if="detail.seatInfo" label="座位信息" :span="2">{{ detail.seatInfo }}</el-descriptions-item>
        <el-descriptions-item v-if="detail.qrCode" label="核验码" :span="2">
          <el-tag type="primary" size="large" effect="dark">{{ detail.qrCode }}</el-tag>
        </el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getOrderList, getOrderDetail, verifyOrder, approveRefund, rejectRefund } from '@/api/order'
import { formatDateTime } from '@/utils/date'
import { ElMessage } from 'element-plus'

const tableData = ref([])
const pageNum = ref(1)
const pageSize = ref(10)
const total = ref(0)
const searchForm = ref({ orderNo: '', status: '', dateRange: null })

const detailVisible = ref(false)
const detail = ref({})

async function loadData() {
  try {
    const params = {
      pageNum: pageNum.value,
      pageSize: pageSize.value,
      orderNo: searchForm.value.orderNo,
      status: searchForm.value.status
    }
    if (searchForm.value.dateRange && searchForm.value.dateRange.length === 2) {
      params.startDate = searchForm.value.dateRange[0]
      params.endDate = searchForm.value.dateRange[1]
    }
    const res = await getOrderList(params)
    tableData.value = res.data?.list || res.data?.records || res.data || []
    total.value = res.data?.total || 0
  } catch (e) {
    console.error('加载订单列表失败:', e)
  }
}

function handleSearch() {
  pageNum.value = 1
  loadData()
}

function handleReset() {
  searchForm.value = { orderNo: '', status: '', dateRange: null }
  handleSearch()
}

async function handleDetail(row) {
  try {
    const res = await getOrderDetail(row.id)
    detail.value = res.data || row
    detailVisible.value = true
  } catch (e) {
    detail.value = row
    detailVisible.value = true
  }
}

async function handleVerify(row) {
  try {
    await verifyOrder(row.id)
    ElMessage.success('核销成功')
    loadData()
  } catch (e) {
    console.error('核销失败:', e)
  }
}

async function handleApproveRefund(row) {
  try {
    await approveRefund(row.id)
    ElMessage.success('退款审批通过')
    loadData()
  } catch (e) {
    console.error('退款审批失败:', e)
  }
}

async function handleRejectRefund(row) {
  try {
    await rejectRefund(row.id)
    ElMessage.success('退款申请已驳回')
    loadData()
  } catch (e) {
    console.error('驳回失败:', e)
  }
}

onMounted(() => {
  loadData()
})
</script>
