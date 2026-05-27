<template>
  <!-- 个人中心 - 个人信息编辑 + 密码修改 + 头像上传 -->
  <div class="page-container">
    <el-row :gutter="20">
      <!-- 左侧 - 头像和基本信息 -->
      <el-col :span="8">
        <div class="profile-card">
          <div class="avatar-section">
            <el-upload
              class="avatar-uploader"
              action="/api/file/upload"
              :headers="uploadHeaders"
              :show-file-list="false"
              :on-success="handleAvatarSuccess"
              :before-upload="beforeUpload"
            >
              <el-avatar :size="100" :src="userStore.avatar" icon="UserFilled" />
              <div class="avatar-overlay">
                <el-icon :size="24" color="#fff"><Camera /></el-icon>
              </div>
            </el-upload>
            <h3 class="profile-name">{{ userStore.userInfo.realName || userStore.username }}</h3>
            <p class="profile-role">{{ userStore.userInfo.roleName || '管理员' }}</p>
          </div>
          <div class="info-list">
            <div class="info-item">
              <el-icon><User /></el-icon>
              <span>用户名：{{ userStore.username }}</span>
            </div>
            <div class="info-item">
              <el-icon><Phone /></el-icon>
              <span>手机号：{{ userStore.userInfo.phone || '未设置' }}</span>
            </div>
            <div class="info-item">
              <el-icon><Calendar /></el-icon>
              <span>注册时间：{{ formatDateTime(userStore.userInfo.createTime) }}</span>
            </div>
          </div>
        </div>
      </el-col>

      <!-- 右侧 - 编辑表单 -->
      <el-col :span="16">
        <div class="edit-card">
          <el-tabs v-model="activeTab">
            <!-- 基本信息 -->
            <el-tab-pane label="基本信息" name="info">
              <el-form ref="infoFormRef" :model="infoForm" :rules="infoRules" label-width="90px" style="max-width: 500px; margin-top: 20px">
                <el-form-item label="姓名" prop="realName">
                  <el-input v-model="infoForm.realName" placeholder="请输入姓名" />
                </el-form-item>
                <el-form-item label="手机号" prop="phone">
                  <el-input v-model="infoForm.phone" placeholder="请输入手机号" />
                </el-form-item>
                <el-form-item label="邮箱">
                  <el-input v-model="infoForm.email" placeholder="请输入邮箱" />
                </el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="handleUpdateInfo">保存修改</el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>

            <!-- 修改密码 -->
            <el-tab-pane label="修改密码" name="password">
              <el-form ref="pwdFormRef" :model="pwdForm" :rules="pwdRules" label-width="100px" style="max-width: 500px; margin-top: 20px">
                <el-form-item label="原密码" prop="oldPassword">
                  <el-input v-model="pwdForm.oldPassword" type="password" placeholder="请输入原密码" show-password />
                </el-form-item>
                <el-form-item label="新密码" prop="newPassword">
                  <el-input v-model="pwdForm.newPassword" type="password" placeholder="请输入新密码" show-password />
                </el-form-item>
                <el-form-item label="确认新密码" prop="confirmPassword">
                  <el-input v-model="pwdForm.confirmPassword" type="password" placeholder="请再次输入新密码" show-password />
                </el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="handleUpdatePassword">修改密码</el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
          </el-tabs>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useUserStore } from '@/store/user'
import { updateProfile, updatePassword } from '@/api/auth'
import { formatDateTime } from '@/utils/date'
import { getToken } from '@/utils/auth'
import { ElMessage } from 'element-plus'

const userStore = useUserStore()
const activeTab = ref('info')

const uploadHeaders = computed(() => ({ token: getToken() }))

/* 基本信息表单 */
const infoFormRef = ref(null)
const infoForm = reactive({
  realName: '',
  phone: '',
  email: ''
})

const infoRules = {
  realName: [{ required: true, message: '请输入姓名', trigger: 'blur' }]
}

/* 密码表单 */
const pwdFormRef = ref(null)
const pwdForm = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const validateConfirmPwd = (rule, value, callback) => {
  if (value !== pwdForm.newPassword) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const pwdRules = {
  oldPassword: [{ required: true, message: '请输入原密码', trigger: 'blur' }],
  newPassword: [{ required: true, message: '请输入新密码', trigger: 'blur' }, { min: 3, message: '密码长度不能少于3位', trigger: 'blur' }],
  confirmPassword: [{ required: true, message: '请确认新密码', trigger: 'blur' }, { validator: validateConfirmPwd, trigger: 'blur' }]
}

/* 初始化表单数据 */
onMounted(() => {
  infoForm.realName = userStore.userInfo.realName || ''
  infoForm.phone = userStore.userInfo.phone || ''
  infoForm.email = userStore.userInfo.email || ''
})

/* 头像上传前校验 */
function beforeUpload(file) {
  const isImage = file.type.startsWith('image/')
  const isLt2M = file.size / 1024 / 1024 < 2
  if (!isImage) { ElMessage.error('只能上传图片文件'); return false }
  if (!isLt2M) { ElMessage.error('头像大小不能超过 2MB'); return false }
  return true
}

/* 头像上传成功 - 同步更新 Pinia Store，Header 头像立即更新 */
function handleAvatarSuccess(res) {
  if (res.code === 0 || res.code === 200) {
    const avatarUrl = res.data || res.url
    userStore.updateUserInfo({ avatar: avatarUrl })
    ElMessage.success('头像更新成功')
  } else {
    ElMessage.error(res.msg || '上传失败')
  }
}

/* 保存基本信息 */
function handleUpdateInfo() {
  infoFormRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      await updateProfile({ id: userStore.userInfo.id, realName: infoForm.realName, phone: infoForm.phone, email: infoForm.email })
      userStore.updateUserInfo(infoForm)
      ElMessage.success('信息更新成功')
    } catch (e) {
      console.error('更新失败:', e)
    }
  })
}

/* 修改密码 */
function handleUpdatePassword() {
  pwdFormRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      await updatePassword(pwdForm)
      ElMessage.success('密码修改成功')
      pwdForm.oldPassword = ''
      pwdForm.newPassword = ''
      pwdForm.confirmPassword = ''
    } catch (e) {
      console.error('密码修改失败:', e)
    }
  })
}
</script>

<style scoped>
.profile-card {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  padding: 32px 24px;
  text-align: center;
}

.avatar-section {
  position: relative;
  display: inline-block;
  margin-bottom: 16px;
}

.avatar-section .el-avatar {
  cursor: pointer;
}

.avatar-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 32px;
  background: rgba(0, 0, 0, 0.4);
  border-radius: 0 0 50px 50px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  opacity: 0;
  transition: opacity 0.3s;
}

.avatar-section:hover .avatar-overlay {
  opacity: 1;
}

.profile-name {
  font-size: 20px;
  color: #333;
  margin: 12px 0 4px;
}

.profile-role {
  font-size: 14px;
  color: #999;
  margin-bottom: 24px;
}

.info-list {
  text-align: left;
  border-top: 1px solid #f0f0f0;
  padding-top: 20px;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 0;
  color: #666;
  font-size: 14px;
}

.info-item .el-icon {
  color: #1677ff;
}

.edit-card {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  padding: 24px;
  min-height: 400px;
}
</style>
