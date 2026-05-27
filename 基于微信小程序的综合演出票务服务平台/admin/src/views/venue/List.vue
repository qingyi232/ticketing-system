<template>
  <!-- 场馆管理 -->
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="场馆名称">
          <el-input v-model="searchForm.name" placeholder="请输入场馆名称" clearable style="width: 200px" />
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
        <h3>场馆列表</h3>
        <el-button type="primary" @click="handleAdd">
          <el-icon><Plus /></el-icon>新增场馆
        </el-button>
      </div>
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="name" label="场馆名称" show-overflow-tooltip />
        <el-table-column prop="address" label="地址" show-overflow-tooltip />
        <el-table-column prop="capacity" label="容纳人数" />
        <el-table-column prop="image" label="图片">
          <template #default="{ row }">
            <el-image v-if="row.image" :src="row.image" :preview-src-list="[row.image]" style="width: 60px; height: 60px; border-radius: 4px" fit="cover" />
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="创建时间">
          <template #default="{ row }">{{ formatDateTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-popconfirm title="确定删除该场馆吗？" @confirm="handleDelete(row)">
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
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
        <el-form-item label="场馆名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入场馆名称" />
        </el-form-item>
        <el-form-item label="地址" prop="address">
          <el-input v-model="form.address" placeholder="请输入场馆地址" />
        </el-form-item>
        <el-form-item label="城市">
          <el-input v-model="form.city" placeholder="请输入城市" />
        </el-form-item>
        <el-form-item label="容纳人数" prop="capacity">
          <el-input-number v-model="form.capacity" :min="0" :max="999999" />
        </el-form-item>
        <el-form-item label="场馆图片">
          <el-upload
            class="avatar-uploader"
            action="/api/file/upload"
            :headers="uploadHeaders"
            :show-file-list="false"
            :on-success="handleUploadSuccess"
            :before-upload="beforeUpload"
          >
            <img v-if="form.image" :src="form.image" class="upload-preview" />
            <el-icon v-else class="avatar-uploader-icon"><Plus /></el-icon>
          </el-upload>
        </el-form-item>
        <el-form-item label="场馆描述">
          <el-input v-model="form.description" type="textarea" :rows="3" placeholder="请输入场馆描述" />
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
import { ref, onMounted, computed } from 'vue'
import { getVenueList, addVenue, updateVenue, deleteVenue } from '@/api/venue'
import { formatDateTime } from '@/utils/date'
import { getToken } from '@/utils/auth'
import { ElMessage } from 'element-plus'

const tableData = ref([])
const pageNum = ref(1)
const pageSize = ref(10)
const total = ref(0)
const searchForm = ref({ name: '' })

const dialogVisible = ref(false)
const dialogTitle = ref('新增场馆')
const formRef = ref(null)
const isEdit = ref(false)

const uploadHeaders = computed(() => ({ token: getToken() }))

const form = ref({
  id: null,
  name: '',
  address: '',
  city: '',
  capacity: 0,
  image: '',
  description: ''
})

const rules = {
  name: [{ required: true, message: '请输入场馆名称', trigger: 'blur' }],
  address: [{ required: true, message: '请输入场馆地址', trigger: 'blur' }]
}

async function loadData() {
  try {
    const res = await getVenueList({ pageNum: pageNum.value, pageSize: pageSize.value, ...searchForm.value })
    tableData.value = res.data?.list || res.data?.records || res.data || []
    total.value = res.data?.total || 0
  } catch (e) {
    console.error('加载场馆列表失败:', e)
  }
}

function handleSearch() {
  pageNum.value = 1
  loadData()
}

function handleReset() {
  searchForm.value = { name: '' }
  handleSearch()
}

function handleAdd() {
  isEdit.value = false
  dialogTitle.value = '新增场馆'
  form.value = { id: null, name: '', address: '', city: '', capacity: 0, image: '', description: '' }
  dialogVisible.value = true
}

function handleEdit(row) {
  isEdit.value = true
  dialogTitle.value = '编辑场馆'
  form.value = { ...row }
  dialogVisible.value = true
}

async function handleDelete(row) {
  try {
    await deleteVenue(row.id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    console.error('删除失败:', e)
  }
}

function beforeUpload(file) {
  const isImage = file.type.startsWith('image/')
  const isLt5M = file.size / 1024 / 1024 < 5
  if (!isImage) { ElMessage.error('只能上传图片文件'); return false }
  if (!isLt5M) { ElMessage.error('图片大小不能超过 5MB'); return false }
  return true
}

function handleUploadSuccess(res) {
  if (res.code === 0 || res.code === 200) {
    form.value.image = res.data || res.url
  } else {
    ElMessage.error(res.msg || '上传失败')
  }
}

function handleSubmit() {
  formRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      if (isEdit.value) {
        await updateVenue(form.value)
        ElMessage.success('更新成功')
      } else {
        await addVenue(form.value)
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
})
</script>
