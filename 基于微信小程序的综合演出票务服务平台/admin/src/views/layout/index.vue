<template>
  <!-- 主布局 - 左侧菜单 + 右侧内容 -->
  <div class="layout-container">
    <Sidebar :collapse="isCollapse" />
    <div class="layout-main" :class="{ 'is-collapse': isCollapse }">
      <Header :collapse="isCollapse" @toggle-collapse="isCollapse = !isCollapse" />
      <Breadcrumb />
      <div class="layout-content">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Sidebar from './Sidebar.vue'
import Header from './Header.vue'
import Breadcrumb from './Breadcrumb.vue'

const isCollapse = ref(false)
</script>

<style scoped>
.layout-container {
  display: flex;
  height: 100vh;
  width: 100%;
}

.layout-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  margin-left: 220px;
  transition: margin-left 0.3s;
  overflow: hidden;
}

.layout-main.is-collapse {
  margin-left: 64px;
}

.layout-content {
  flex: 1;
  overflow-y: auto;
  background: #f0f2f5;
}
</style>
