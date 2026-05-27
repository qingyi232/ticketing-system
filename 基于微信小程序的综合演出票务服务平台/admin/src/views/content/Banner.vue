<template>
  <!-- 轮播图管理 -->
  <div class="page-container">
    <div class="table-card">
      <div class="table-header">
        <h3>轮播图列表</h3>
        <el-button type="primary" @click="handleAdd">
          <el-icon><Plus /></el-icon>新增轮播图
        </el-button>
      </div>
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="title" label="标题" show-overflow-tooltip />
        <el-table-column prop="image" label="图片">
          <template #default="{ row }">
            <el-image v-if="row.image" :src="row.image" :preview-src-list="[row.image]" style="width: 120px; height: 60px; border-radius: 4px" fit="cover" />
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="linkType" label="链接类型" />
        <el-table-column prop="linkId" label="链接ID" />
        <el-table-column prop="sortOrder" label="排序" />
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag v-if="row.status === 1" type="success">启用</el-tag>
            <el-tag v-else type="info">禁用</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="创建时间">
          <template #default="{ row }">{{ formatDateTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-popconfirm title="确定删除该轮播图吗？" @confirm="handleDelete(row)">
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
      <el-form ref="formRef" :model="form" :rules="rules" label-width="90px">
        <el-form-item label="标题" prop="title">
          <el-input v-model="form.title" placeholder="请输入轮播图标题" />
        </el-form-item>
        <el-form-item label="图片" prop="image">
          <el-upload
            class="avatar-uploader"
            action="/api/file/upload"
            :headers="uploadHeaders"
            :show-file-list="false"
            :on-success="handleUploadSuccess"
            :before-upload="beforeUpload"
          >
            <img v-if="form.image" :src="form.image" style="width: 200px; height: 100px; object-fit: cover; border-radius: 8px" />
            <el-icon v-else class="avatar-uploader-icon" style="width: 200px; height: 100px"><Plus /></el-icon>
          </el-upload>
        </el-form-item>
        <el-form-item label="链接类型">
          <el-input v-model="form.linkType" placeholder="请输入链接类型" />
        </el-form-item>
        <el-form-item label="链接ID">
          <el-input v-model="form.linkId" placeholder="请输入链接ID" />
        </el-form-item>
        <el-form-item label="排序">
          <el-input-number v-model="form.sortOrder" :min="0" :max="999" />
        </el-form-item>
        <el-form-item label="状态">
          <el-radio-group v-model="form.status">
            <el-radio :value="1">启用</el-radio>
            <el-radio :value="0">禁用</el-radio>
          </el-radio-group>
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
import { getBannerList, addBanner, updateBanner, deleteBanner } from '@/api/banner'
import { formatDateTime } from '@/utils/date'
import { getToken } from '@/utils/auth'
import { ElMessage } from 'element-plus'

const tableData = ref([])
const pageNum = ref(1)
const pageSize = ref(10)
const total = ref(0)

const dialogVisible = ref(false)
const dialogTitle = ref('新增轮播图')
const formRef = ref(null)
const isEdit = ref(false)

const uploadHeaders = computed(() => ({ token: getToken() }))

const form = ref({
  id: null,
  title: '',
  image: '',
  linkType: '',
  linkId: '',
  sortOrder: 0,
  status: 1
})

const rules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  image: [{ required: true, message: '请上传图片', trigger: 'change' }]
}

async function loadData() {
  try {
    const res = await getBannerList({ pageNum: pageNum.value, pageSize: pageSize.value })
    tableData.value = res.data?.list || res.data?.records || res.data || []
    total.value = res.data?.total || 0
  } catch (e) {
    console.error('加载轮播图列表失败:', e)
  }
}

function handleAdd() {
  isEdit.value = false
  dialogTitle.value = '新增轮播图'
  form.value = { id: null, title: '', image: '', linkType: '', linkId: '', sortOrder: 0, status: 1 }
  dialogVisible.value = true
}

function handleEdit(row) {
  isEdit.value = true
  dialogTitle.value = '编辑轮播图'
  form.value = { ...row }
  dialogVisible.value = true
}

async function handleDelete(row) {
  try {
    await deleteBanner(row.id)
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
        await updateBanner(form.value)
        ElMessage.success('更新成功')
      } else {
        await addBanner(form.value)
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
