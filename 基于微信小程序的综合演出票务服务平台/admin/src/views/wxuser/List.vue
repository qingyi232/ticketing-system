<template>
  <!-- 微信用户管理 -->
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="昵称">
          <el-input v-model="searchForm.nickname" placeholder="请输入用户昵称" clearable style="width: 200px" />
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="searchForm.phone" placeholder="请输入手机号" clearable style="width: 200px" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态" clearable style="width: 200px">
            <el-option label="正常" :value="0" />
            <el-option label="禁用" :value="1" />
          </el-select>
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
        <h3>微信用户列表</h3>
      </div>
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="avatar" label="头像">
          <template #default="{ row }">
            <el-avatar :size="36" :src="row.avatar" icon="UserFilled" />
          </template>
        </el-table-column>
        <el-table-column prop="nickname" label="昵称" />
        <el-table-column prop="phone" label="手机号" />
        <el-table-column prop="gender" label="性别">
          <template #default="{ row }">
            <span v-if="row.gender === 1">男</span>
            <span v-else-if="row.gender === 2">女</span>
            <span v-else>未知</span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag v-if="row.status === 0" type="success">正常</el-tag>
            <el-tag v-else type="danger">禁用</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="注册时间">
          <template #default="{ row }">{{ formatDateTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-switch
              v-model="row.status"
              :active-value="0"
              :inactive-value="1"
              active-text="正常"
              inactive-text="禁用"
              @change="handleToggleStatus(row)"
            />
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
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getWxUserList, toggleWxUserStatus } from '@/api/wxUser'
import { formatDateTime } from '@/utils/date'
import { ElMessage } from 'element-plus'

const tableData = ref([])
const pageNum = ref(1)
const pageSize = ref(10)
const total = ref(0)
const searchForm = ref({ nickname: '', phone: '', status: '' })

async function loadData() {
  try {
    const res = await getWxUserList({ pageNum: pageNum.value, pageSize: pageSize.value, ...searchForm.value })
    tableData.value = res.data?.list || res.data?.records || res.data || []
    total.value = res.data?.total || 0
  } catch (e) {
    console.error('加载微信用户列表失败:', e)
  }
}

function handleSearch() {
  pageNum.value = 1
  loadData()
}

function handleReset() {
  searchForm.value = { nickname: '', phone: '', status: '' }
  handleSearch()
}

async function handleToggleStatus(row) {
  try {
    await toggleWxUserStatus(row.id)
    ElMessage.success('状态更新成功')
  } catch (e) {
    row.status = row.status === 0 ? 1 : 0
    console.error('状态更新失败:', e)
  }
}

onMounted(() => {
  loadData()
})
</script>
