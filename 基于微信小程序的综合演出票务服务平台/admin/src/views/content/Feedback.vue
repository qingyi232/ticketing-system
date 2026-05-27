<template>
  <!-- 意见反馈管理 -->
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态" clearable style="width: 200px">
            <el-option label="待回复" :value="0" />
            <el-option label="已回复" :value="1" />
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
        <h3>反馈列表</h3>
      </div>
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="userNickname" label="用户" />
        <el-table-column prop="content" label="反馈内容" show-overflow-tooltip />
        <el-table-column prop="images" label="图片">
          <template #default="{ row }">
            <template v-if="row.images">
              <el-image
                v-for="(img, idx) in row.images.split(',')"
                :key="idx"
                :src="img"
                :preview-src-list="row.images.split(',')"
                style="width: 40px; height: 40px; border-radius: 4px; margin-right: 4px"
                fit="cover"
              />
            </template>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="reply" label="回复内容" show-overflow-tooltip>
          <template #default="{ row }">
            <span v-if="row.reply">{{ row.reply }}</span>
            <span v-else style="color: #999">未回复</span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag v-if="row.status === 0" type="warning">待回复</el-tag>
            <el-tag v-else type="success">已回复</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="反馈时间">
          <template #default="{ row }">{{ formatDateTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleReply(row)">
              {{ row.status === 0 ? '回复' : '查看回复' }}
            </el-button>
            <el-popconfirm title="确定删除该反馈吗？" @confirm="handleDelete(row)">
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

    <!-- 回复对话框 -->
    <el-dialog v-model="replyDialogVisible" title="回复反馈" width="550px" destroy-on-close>
      <div style="margin-bottom: 16px; padding: 12px; background: #f5f5f5; border-radius: 8px">
        <p style="font-weight: 600; margin-bottom: 8px">用户反馈：</p>
        <p style="color: #666">{{ currentFeedback.content }}</p>
      </div>
      <el-form ref="replyFormRef" :model="replyForm" :rules="replyRules" label-width="80px">
        <el-form-item label="回复内容" prop="reply">
          <el-input v-model="replyForm.reply" type="textarea" :rows="4" placeholder="请输入回复内容" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="replyDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmitReply">提交回复</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getFeedbackList, replyFeedback, deleteFeedback } from '@/api/feedback'
import { formatDateTime } from '@/utils/date'
import { ElMessage } from 'element-plus'

const tableData = ref([])
const pageNum = ref(1)
const pageSize = ref(10)
const total = ref(0)
const searchForm = ref({ status: '' })

const replyDialogVisible = ref(false)
const replyFormRef = ref(null)
const currentFeedback = ref({})
const replyForm = ref({ reply: '' })

const replyRules = {
  reply: [{ required: true, message: '请输入回复内容', trigger: 'blur' }]
}

async function loadData() {
  try {
    const res = await getFeedbackList({ pageNum: pageNum.value, pageSize: pageSize.value, ...searchForm.value })
    tableData.value = res.data?.list || res.data?.records || res.data || []
    total.value = res.data?.total || 0
  } catch (e) {
    console.error('加载反馈列表失败:', e)
  }
}

function handleSearch() {
  pageNum.value = 1
  loadData()
}

function handleReset() {
  searchForm.value = { status: '' }
  handleSearch()
}

function handleReply(row) {
  currentFeedback.value = row
  replyForm.value = { reply: row.reply || '' }
  replyDialogVisible.value = true
}

async function handleSubmitReply() {
  replyFormRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      await replyFeedback({
        id: currentFeedback.value.id,
        reply: replyForm.value.reply
      })
      ElMessage.success('回复成功')
      replyDialogVisible.value = false
      loadData()
    } catch (e) {
      console.error('回复失败:', e)
    }
  })
}

async function handleDelete(row) {
  try {
    await deleteFeedback(row.id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    console.error('删除失败:', e)
  }
}

onMounted(() => {
  loadData()
})
</script>
