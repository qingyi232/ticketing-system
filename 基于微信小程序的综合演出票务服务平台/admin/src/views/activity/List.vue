<template>
  <!-- 活动管理列表 -->
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="活动名称">
          <el-input v-model="searchForm.name" placeholder="请输入活动名称" clearable style="width: 200px" />
        </el-form-item>
        <el-form-item label="活动分类">
          <el-select v-model="searchForm.categoryId" placeholder="请选择分类" clearable style="width: 200px">
            <el-option v-for="cat in categoryList" :key="cat.id" :label="cat.name" :value="cat.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态" clearable style="width: 200px">
            <el-option label="未上架" :value="0" />
            <el-option label="已上架" :value="1" />
            <el-option label="已下架" :value="2" />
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
        <h3>活动列表</h3>
        <el-button type="primary" @click="handleAdd">
          <el-icon><Plus /></el-icon>新增活动
        </el-button>
      </div>
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="name" label="活动名称" show-overflow-tooltip />
        <el-table-column prop="categoryName" label="分类" />
        <el-table-column prop="coverImage" label="海报">
          <template #default="{ row }">
            <el-image v-if="row.coverImage" :src="row.coverImage" :preview-src-list="[row.coverImage]" style="width: 60px; height: 60px; border-radius: 4px" fit="cover" />
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="venueName" label="场馆" show-overflow-tooltip />
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag v-if="row.status === 0" type="info">未上架</el-tag>
            <el-tag v-else-if="row.status === 1" type="success">已上架</el-tag>
            <el-tag v-else type="danger">已下架</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="创建时间">
          <template #default="{ row }">{{ formatDateTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-button v-if="row.status === 0" type="success" link @click="handleChangeStatus(row, 1)">上架</el-button>
            <el-button v-if="row.status === 1" type="warning" link @click="handleChangeStatus(row, 2)">下架</el-button>
            <el-popconfirm title="确定删除该活动吗？" @confirm="handleDelete(row)">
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
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="700px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
        <el-form-item label="活动名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入活动名称" />
        </el-form-item>
        <el-form-item label="活动分类" prop="categoryId">
          <el-select v-model="form.categoryId" placeholder="请选择分类" style="width: 100%">
            <el-option v-for="cat in categoryList" :key="cat.id" :label="cat.name" :value="cat.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="演出场馆" prop="venueId">
          <el-select v-model="form.venueId" placeholder="请选择场馆" clearable filterable style="width: 100%">
            <el-option v-for="v in venueList" :key="v.id" :label="v.name" :value="v.id">
              <span>{{ v.name }}</span>
              <span style="float: right; color: #999; font-size: 12px">{{ v.address }}</span>
            </el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="活动海报" prop="coverImage">
          <el-upload
            class="avatar-uploader"
            action="/api/file/upload"
            :headers="uploadHeaders"
            :show-file-list="false"
            :on-success="(res) => handleUploadSuccess(res, 'coverImage')"
            :before-upload="beforeUpload"
          >
            <img v-if="form.coverImage" :src="form.coverImage" class="upload-preview" />
            <el-icon v-else class="avatar-uploader-icon"><Plus /></el-icon>
          </el-upload>
        </el-form-item>
        <el-form-item label="详情图片">
          <el-upload
            action="/api/file/upload"
            :headers="uploadHeaders"
            list-type="picture-card"
            :file-list="detailImageList"
            :on-success="handleDetailImageSuccess"
            :on-remove="handleDetailImageRemove"
            :before-upload="beforeUpload"
          >
            <el-icon><Plus /></el-icon>
          </el-upload>
        </el-form-item>
        <el-form-item label="选座购票">
          <el-switch v-model="form.hasSeat" :active-value="1" :inactive-value="0" active-text="开启" inactive-text="关闭" />
          <span style="margin-left: 10px; font-size: 12px; color: #999">开启后用户购票时需要选择座位</span>
        </el-form-item>
        <el-form-item label="活动描述">
          <el-input v-model="form.description" type="textarea" :rows="4" placeholder="请输入活动描述" />
        </el-form-item>
        <el-form-item label="活动地点">
          <el-input v-model="form.address" placeholder="请输入活动地点" />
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
import { getActivityList, addActivity, updateActivity, deleteActivity, changeStatus } from '@/api/activity'
import { getCategoryList } from '@/api/category'
import { getAllVenues } from '@/api/venue'
import { formatDateTime } from '@/utils/date'
import { getToken } from '@/utils/auth'
import { ElMessage } from 'element-plus'

const tableData = ref([])
const pageNum = ref(1)
const pageSize = ref(10)
const total = ref(0)
const categoryList = ref([])
const venueList = ref([])
const searchForm = ref({ name: '', categoryId: '', status: '' })

const dialogVisible = ref(false)
const dialogTitle = ref('新增活动')
const formRef = ref(null)
const isEdit = ref(false)
const detailImageList = ref([])

/* 上传请求头 */
const uploadHeaders = computed(() => ({ token: getToken() }))

const form = ref({
  id: null,
  name: '',
  categoryId: null,
  venueId: null,
  coverImage: '',
  images: '',
  description: '',
  address: ''
})

const rules = {
  name: [{ required: true, message: '请输入活动名称', trigger: 'blur' }],
  categoryId: [{ required: true, message: '请选择活动分类', trigger: 'change' }]
}

/* 加载活动列表 */
async function loadData() {
  try {
    const res = await getActivityList({ pageNum: pageNum.value, pageSize: pageSize.value, ...searchForm.value })
    tableData.value = res.data?.list || res.data?.records || res.data || []
    total.value = res.data?.total || 0
  } catch (e) {
    console.error('加载活动列表失败:', e)
  }
}

/* 加载分类列表 */
async function loadCategories() {
  try {
    const res = await getCategoryList({ pageNum: 1, pageSize: 100 })
    categoryList.value = res.data?.list || res.data?.records || res.data || []
  } catch (e) {
    console.error('加载分类列表失败:', e)
  }
}

/* 加载场馆列表 */
async function loadVenues() {
  try {
    const res = await getAllVenues()
    venueList.value = res.data || []
  } catch (e) {
    console.error('加载场馆列表失败:', e)
  }
}

function handleSearch() {
  pageNum.value = 1
  loadData()
}

function handleReset() {
  searchForm.value = { name: '', categoryId: '', status: '' }
  handleSearch()
}

function handleAdd() {
  isEdit.value = false
  dialogTitle.value = '新增活动'
  form.value = { id: null, name: '', categoryId: null, venueId: null, coverImage: '', images: '', description: '', address: '', hasSeat: 0 }
  detailImageList.value = []
  dialogVisible.value = true
}

function handleEdit(row) {
  isEdit.value = true
  dialogTitle.value = '编辑活动'
  form.value = { ...row }
  detailImageList.value = row.images
    ? row.images.split(',').map((url, idx) => ({ name: `image_${idx}`, url }))
    : []
  dialogVisible.value = true
}

async function handleDelete(row) {
  try {
    await deleteActivity(row.id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    console.error('删除失败:', e)
  }
}

async function handleChangeStatus(row, status) {
  try {
    await changeStatus(row.id, status)
    ElMessage.success('操作成功')
    loadData()
  } catch (e) {
    console.error('状态修改失败:', e)
  }
}

/* 上传前校验 */
function beforeUpload(file) {
  const isImage = file.type.startsWith('image/')
  const isLt5M = file.size / 1024 / 1024 < 5
  if (!isImage) {
    ElMessage.error('只能上传图片文件')
    return false
  }
  if (!isLt5M) {
    ElMessage.error('图片大小不能超过 5MB')
    return false
  }
  return true
}

/* 海报上传成功 */
function handleUploadSuccess(res, field) {
  if (res.code === 0 || res.code === 200) {
    form.value[field] = res.data || res.url
  } else {
    ElMessage.error(res.msg || '上传失败')
  }
}

/* 详情图片上传成功 */
function handleDetailImageSuccess(res, file, fileList) {
  if (res.code === 0 || res.code === 200) {
    const url = res.data || res.url
    file.url = url
    updateDetailImages(fileList)
  }
}

/* 详情图片移除 */
function handleDetailImageRemove(file, fileList) {
  updateDetailImages(fileList)
}

/* 更新详情图片字段 */
function updateDetailImages(fileList) {
  form.value.images = fileList.map(f => f.url || f.response?.data || f.response?.url).filter(Boolean).join(',')
}

function handleSubmit() {
  formRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      if (isEdit.value) {
        await updateActivity(form.value)
        ElMessage.success('更新成功')
      } else {
        await addActivity(form.value)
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
  loadCategories()
  loadVenues()
})
</script>
