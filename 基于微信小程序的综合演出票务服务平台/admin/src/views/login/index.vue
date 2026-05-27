<template>
  <div class="login-page">
    <div class="login-left">
      <div class="brand-area">
        <div class="brand-text">
          <h1>综合演出票务服务平台</h1>
          <p>一站式演出票务管理，让每一场精彩触手可及</p>
        </div>
        <div class="brand-stats">
          <div class="stat-item">
            <span class="stat-num">1200+</span>
            <span class="stat-label">演出活动</span>
          </div>
          <div class="stat-divider"></div>
          <div class="stat-item">
            <span class="stat-num">50万+</span>
            <span class="stat-label">服务用户</span>
          </div>
          <div class="stat-divider"></div>
          <div class="stat-item">
            <span class="stat-num">98%</span>
            <span class="stat-label">好评率</span>
          </div>
        </div>
      </div>
    </div>
    <div class="login-right">
      <div class="form-wrapper">
        <div class="form-top">
          <h2>欢迎登录</h2>
          <p>请输入您的账号信息</p>
        </div>
        <el-form ref="loginFormRef" :model="loginForm" :rules="loginRules" size="large" class="login-form">
          <el-form-item prop="username">
            <el-input v-model="loginForm.username" placeholder="用户名">
              <template #prefix><el-icon><User /></el-icon></template>
            </el-input>
          </el-form-item>
          <el-form-item prop="password">
            <el-input v-model="loginForm.password" type="password" placeholder="密码" show-password @keyup.enter="handleLogin">
              <template #prefix><el-icon><Lock /></el-icon></template>
            </el-input>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" :loading="loading" class="login-btn" @click="handleLogin">登 录</el-button>
          </el-form-item>
        </el-form>
        <div class="form-bottom">
          <span>还没有账号？</span>
          <router-link to="/register">立即注册</router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()
const loginFormRef = ref(null)
const loading = ref(false)

const loginForm = reactive({
  username: '',
  password: ''
})

const loginRules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }, { min: 3, message: '密码长度不能少于3位', trigger: 'blur' }]
}

const handleLogin = () => {
  loginFormRef.value.validate(async (valid) => {
    if (!valid) return
    loading.value = true
    try {
      await userStore.login(loginForm)
      ElMessage.success('登录成功')
      router.push('/')
    } catch (error) {
      console.error('登录失败:', error)
    } finally {
      loading.value = false
    }
  })
}
</script>

<style scoped>
.login-page {
  width: 100%;
  height: 100vh;
  display: flex;
}

.login-left {
  flex: 1;
  background: url('@/assets/login-bg.jpg') center/cover no-repeat;
  position: relative;
  display: flex;
  align-items: flex-end;
  padding: 60px;
}

.login-left::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0,0,0,.75) 0%, rgba(0,0,0,.25) 50%, rgba(0,0,0,.15) 100%);
}

.brand-area {
  position: relative;
  z-index: 1;
  color: #fff;
  width: 100%;
}

.brand-text h1 {
  font-size: 32px;
  font-weight: 700;
  letter-spacing: 1px;
  margin-bottom: 12px;
  line-height: 1.3;
}

.brand-text p {
  font-size: 15px;
  color: rgba(255,255,255,.75);
  margin-bottom: 40px;
}

.brand-stats {
  display: flex;
  align-items: center;
  gap: 32px;
}

.stat-item {
  display: flex;
  flex-direction: column;
}

.stat-num {
  font-size: 26px;
  font-weight: 700;
  line-height: 1.2;
}

.stat-label {
  font-size: 13px;
  color: rgba(255,255,255,.6);
  margin-top: 4px;
}

.stat-divider {
  width: 1px;
  height: 36px;
  background: rgba(255,255,255,.2);
}

.login-right {
  width: 480px;
  min-width: 480px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #fff;
}

.form-wrapper {
  width: 340px;
}

.form-top {
  margin-bottom: 36px;
}

.form-top h2 {
  font-size: 26px;
  font-weight: 700;
  color: #1a1a1a;
  margin-bottom: 8px;
}

.form-top p {
  font-size: 14px;
  color: #999;
}

.login-form :deep(.el-input__wrapper) {
  padding: 4px 12px;
  border-radius: 8px;
  box-shadow: 0 0 0 1px #dcdfe6 inset;
  transition: box-shadow .2s;
}

.login-form :deep(.el-input__wrapper:hover) {
  box-shadow: 0 0 0 1px #b0b5bd inset;
}

.login-form :deep(.el-input__wrapper.is-focus) {
  box-shadow: 0 0 0 1px #1677ff inset;
}

.login-form :deep(.el-input__inner) {
  height: 40px;
}

.login-form :deep(.el-form-item) {
  margin-bottom: 22px;
}

.login-btn {
  width: 100%;
  height: 46px;
  font-size: 16px;
  font-weight: 600;
  border-radius: 8px;
  letter-spacing: 6px;
}

.form-bottom {
  text-align: center;
  font-size: 14px;
  color: #999;
  margin-top: 20px;
}

.form-bottom a {
  color: #1677ff;
  font-weight: 500;
  margin-left: 4px;
  text-decoration: none;
}

.form-bottom a:hover {
  color: #0958d9;
}

@media (max-width: 900px) {
  .login-left { display: none; }
  .login-right {
    width: 100%;
    min-width: unset;
  }
}
</style>
