<template>
  <div class="verify-container">
    <div class="page-header">
      <h2>扫码核销</h2>
      <p class="header-desc">扫描或输入用户的入场核验码完成核销</p>
    </div>

    <el-row :gutter="24">
      <!-- 手动输入核验码 -->
      <el-col :span="12">
        <el-card class="verify-card">
          <template #header>
            <div class="card-header">
              <el-icon><Edit /></el-icon>
              <span>手动输入核验码</span>
            </div>
          </template>
          <el-input
            v-model="verifyCode"
            placeholder="请输入核验码"
            size="large"
            clearable
            @keyup.enter="handleVerify"
          >
            <template #prefix>
              <el-icon><Ticket /></el-icon>
            </template>
          </el-input>
          <el-button
            type="primary"
            size="large"
            :loading="verifying"
            :disabled="!verifyCode.trim()"
            style="width: 100%; margin-top: 16px"
            @click="handleVerify"
          >
            核销
          </el-button>
        </el-card>
      </el-col>

      <!-- 摄像头扫码 -->
      <el-col :span="12">
        <el-card class="verify-card">
          <template #header>
            <div class="card-header">
              <el-icon><Camera /></el-icon>
              <span>摄像头扫码</span>
            </div>
          </template>
          <div class="camera-area">
            <video
              v-show="cameraActive"
              ref="videoRef"
              autoplay
              playsinline
              class="camera-video"
            />
            <div v-if="!cameraActive" class="camera-placeholder" @click="startCamera">
              <el-icon :size="48"><VideoCamera /></el-icon>
              <p>点击开启摄像头</p>
            </div>
          </div>
          <div class="camera-actions">
            <el-button v-if="!cameraActive" type="primary" @click="startCamera">
              <el-icon><VideoCamera /></el-icon> 开启摄像头
            </el-button>
            <el-button v-else type="danger" @click="stopCamera">
              <el-icon><Close /></el-icon> 关闭摄像头
            </el-button>
            <el-upload
              :show-file-list="false"
              :before-upload="handleImageUpload"
              accept="image/*"
            >
              <el-button type="info">
                <el-icon><Picture /></el-icon> 上传图片识别
              </el-button>
            </el-upload>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 核销结果 -->
    <el-card v-if="verifyResult" class="result-card" :class="verifyResult.success ? 'success' : 'error'">
      <div class="result-content">
        <el-icon :size="48">
          <CircleCheckFilled v-if="verifyResult.success" />
          <CircleCloseFilled v-else />
        </el-icon>
        <div class="result-info">
          <h3>{{ verifyResult.success ? '核销成功' : '核销失败' }}</h3>
          <p>{{ verifyResult.message }}</p>
          <div v-if="verifyResult.order" class="order-info">
            <p><strong>订单号：</strong>{{ verifyResult.order.orderNo }}</p>
            <p><strong>活动：</strong>{{ verifyResult.order.activityName }}</p>
            <p><strong>票种：</strong>{{ verifyResult.order.ticketTypeName }}</p>
            <p><strong>数量：</strong>{{ verifyResult.order.quantity }} 张</p>
            <p v-if="verifyResult.order.seatInfo"><strong>座位：</strong>{{ verifyResult.order.seatInfo }}</p>
            <p><strong>联系人：</strong>{{ verifyResult.order.contactName }} {{ verifyResult.order.contactPhone }}</p>
          </div>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onUnmounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Edit, Ticket, Camera, VideoCamera, Close, Picture, CircleCheckFilled, CircleCloseFilled } from '@element-plus/icons-vue'
import { verifyByCode } from '@/api/order'
import jsQR from 'jsqr'

const verifyCode = ref('')
const verifying = ref(false)
const verifyResult = ref(null)
const cameraActive = ref(false)
const videoRef = ref(null)
let mediaStream = null
let scanInterval = null

async function handleVerify() {
  const code = verifyCode.value.trim()
  if (!code) {
    ElMessage.warning('请输入核验码')
    return
  }
  verifying.value = true
  verifyResult.value = null
  try {
    const res = await verifyByCode(code)
    verifyResult.value = {
      success: true,
      message: '订单已核销成功，入场码已失效',
      order: res.data
    }
    verifyCode.value = ''
    ElMessage.success('核销成功')
  } catch (e) {
    verifyResult.value = {
      success: false,
      message: e.message || '核销失败',
      order: null
    }
  }
  verifying.value = false
}

async function startCamera() {
  try {
    mediaStream = await navigator.mediaDevices.getUserMedia({
      video: { facingMode: 'environment', width: 640, height: 480 }
    })
    cameraActive.value = true
    setTimeout(() => {
      if (videoRef.value) {
        videoRef.value.srcObject = mediaStream
        startScanning()
      }
    }, 100)
    ElMessage.info('摄像头已开启，对准二维码自动识别')
  } catch (e) {
    ElMessage.error('无法访问摄像头，请检查权限设置')
  }
}

function startScanning() {
  const canvas = document.createElement('canvas')
  const ctx = canvas.getContext('2d')
  scanInterval = setInterval(() => {
    if (!videoRef.value || !cameraActive.value) return
    const video = videoRef.value
    if (video.readyState !== video.HAVE_ENOUGH_DATA) return
    canvas.width = video.videoWidth
    canvas.height = video.videoHeight
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height)
    const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height)
    const qrResult = jsQR(imageData.data, imageData.width, imageData.height)
    if (qrResult && qrResult.data) {
      verifyCode.value = qrResult.data
      ElMessage.success(`扫描识别：${qrResult.data}`)
      stopCamera()
      handleVerify()
    }
  }, 500)
}

function stopCamera() {
  if (mediaStream) {
    mediaStream.getTracks().forEach(track => track.stop())
    mediaStream = null
  }
  if (scanInterval) {
    clearInterval(scanInterval)
    scanInterval = null
  }
  cameraActive.value = false
}

function handleImageUpload(file) {
  const reader = new FileReader()
  reader.onload = () => {
    const img = new Image()
    img.onload = () => {
      const canvas = document.createElement('canvas')
      canvas.width = img.width
      canvas.height = img.height
      const ctx = canvas.getContext('2d')
      ctx.drawImage(img, 0, 0)
      const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height)
      const qrResult = jsQR(imageData.data, imageData.width, imageData.height)
      if (qrResult && qrResult.data) {
        verifyCode.value = qrResult.data
        ElMessage.success(`识别成功：${qrResult.data}`)
        handleVerify()
      } else {
        ElMessage.error('未能识别图片中的二维码，请确认图片清晰度或手动输入核验码')
      }
    }
    img.src = reader.result
  }
  reader.readAsDataURL(file)
  return false
}

onUnmounted(() => {
  stopCamera()
})
</script>

<style scoped>
.verify-container {
  padding: 20px;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h2 {
  margin: 0 0 8px 0;
  font-size: 22px;
  color: #222;
}

.header-desc {
  color: #999;
  font-size: 14px;
  margin: 0;
}

.verify-card {
  min-height: 320px;
}

.card-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 16px;
  font-weight: 600;
}

.camera-area {
  width: 100%;
  height: 240px;
  background: #f0f0f0;
  border-radius: 8px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 16px;
}

.camera-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.camera-placeholder {
  text-align: center;
  color: #999;
  cursor: pointer;
}

.camera-placeholder:hover {
  color: #1677ff;
}

.camera-placeholder p {
  margin-top: 8px;
}

.camera-actions {
  display: flex;
  gap: 12px;
}

.result-card {
  margin-top: 24px;
}

.result-card.success {
  border-left: 4px solid #52c41a;
}

.result-card.error {
  border-left: 4px solid #ff4d4f;
}

.result-content {
  display: flex;
  align-items: flex-start;
  gap: 20px;
}

.result-card.success .result-content .el-icon {
  color: #52c41a;
}

.result-card.error .result-content .el-icon {
  color: #ff4d4f;
}

.result-info h3 {
  margin: 0 0 8px 0;
  font-size: 18px;
}

.result-info p {
  margin: 4px 0;
  color: #666;
}

.order-info {
  margin-top: 12px;
  padding: 12px;
  background: #f9f9f9;
  border-radius: 6px;
}

.order-info p {
  margin: 4px 0;
  font-size: 14px;
}
</style>
