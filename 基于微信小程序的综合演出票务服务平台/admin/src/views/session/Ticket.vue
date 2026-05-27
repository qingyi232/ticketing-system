<template>
  <!-- 票种管理 -->
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="关联场次">
          <el-select v-model="searchForm.sessionId" placeholder="请选择场次" clearable filterable style="width: 200px">
            <el-option v-for="s in sessionList" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="票种名称">
          <el-input v-model="searchForm.name" placeholder="请输入票种名称" clearable style="width: 200px" />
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
        <h3>票种列表</h3>
        <el-button type="primary" @click="handleAdd">
          <el-icon><Plus /></el-icon>新增票种
        </el-button>
      </div>
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="name" label="票种名称" />
        <el-table-column prop="price" label="价格（元）">
          <template #default="{ row }">
            <span style="color: #ff4d4f; font-weight: 600">¥{{ row.price }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="totalCount" label="总库存" />
        <el-table-column prop="remainCount" label="剩余库存" />
        <el-table-column prop="createTime" label="创建时间">
          <template #default="{ row }">{{ formatDateTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-popconfirm title="确定删除该票种吗？" @confirm="handleDelete(row)">
              <template #reference>
                <el-button type="danger" link>删除</el-button>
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

    <!-- 新增/编辑对话框 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="550px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
        <el-form-item label="关联场次" prop="sessionId">
          <el-select v-model="form.sessionId" placeholder="请选择场次" filterable style="width: 100%">
            <el-option v-for="s in sessionList" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="票种名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入票种名称，如 VIP票、普通票" />
        </el-form-item>
        <el-form-item label="价格（元）" prop="price">
          <el-input-number v-model="form.price" :min="0" :precision="2" :step="10" />
        </el-form-item>
        <el-form-item label="总库存" prop="totalCount">
          <el-input-number v-model="form.totalCount" :min="0" :max="999999" />
        </el-form-item>
        <el-form-item label="剩余库存" prop="remainCount">
          <el-input-number v-model="form.remainCount" :min="0" :max="999999" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getTicketTypeList, addTicketType, updateTicketType, deleteTicketType } from '@/api/ticket'
import { getSessionList } from '@/api/session'
import { formatDateTime } from '@/utils/date'
import { ElMessage } from 'element-plus'

const tableData = ref([])
const pageNum = ref(1)
const pageSize = ref(10)
const total = ref(0)
const sessionList = ref([])
const searchForm = ref({ sessionId: '', name: '' })

const dialogVisible = ref(false)
const dialogTitle = ref('新增票种')
const formRef = ref(null)
const isEdit = ref(false)

const form = ref({
  id: null,
  sessionId: null,
  name: '',
  price: 0,
  totalCount: 0,
  remainCount: 0
})

const rules = {
  sessionId: [{ required: true, message: '请选择关联场次', trigger: 'change' }],
  name: [{ required: true, message: '请输入票种名称', trigger: 'blur' }],
  price: [{ required: true, message: '请输入价格', trigger: 'blur' }],
  totalCount: [{ required: true, message: '请输入总库存', trigger: 'blur' }]
}

async function loadData() {
  try {
    const res = await getTicketTypeList({ pageNum: pageNum.value, pageSize: pageSize.value, ...searchForm.value })
    tableData.value = res.data?.list || res.data?.records || res.data || []
    total.value = res.data?.total || 0
  } catch (e) {
    console.error('加载票种列表失败:', e)
  }
}

async function loadSessions() {
  try {
    const res = await getSessionList({ pageNum: 1, pageSize: 200 })
    sessionList.value = res.data?.list || res.data?.records || res.data || []
  } catch (e) {
    console.error('加载场次列表失败:', e)
  }
}

function handleSearch() {
  pageNum.value = 1
  loadData()
}

function handleReset() {
  searchForm.value = { sessionId: '', name: '' }
  handleSearch()
}

function handleAdd() {
  isEdit.value = false
  dialogTitle.value = '新增票种'
  form.value = { id: null, sessionId: null, name: '', price: 0, totalCount: 0, remainCount: 0 }
  dialogVisible.value = true
}

function handleEdit(row) {
  isEdit.value = true
  dialogTitle.value = '编辑票种'
  form.value = { ...row }
  dialogVisible.value = true
}

async function handleDelete(row) {
  try {
    await deleteTicketType(row.id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    console.error('删除失败:', e)
  }
}

function handleSubmit() {
  formRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      if (isEdit.value) {
        await updateTicketType(form.value)
        ElMessage.success('更新成功')
      } else {
        await addTicketType(form.value)
        ElMessage.success('新增成功')
      }
      dialogVisible.value = false
      loadData()
    } catch (e) {
      console.error('操作失败:', e)
    }
  })
}

onMounted(() => {
  loadData()
  loadSessions()
})
</script>
