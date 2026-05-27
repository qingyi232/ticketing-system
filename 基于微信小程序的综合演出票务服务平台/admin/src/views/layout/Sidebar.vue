<template>
  <!-- 侧边栏 - 动态菜单渲染 -->
  <div class="sidebar-container" :class="{ 'is-collapse': collapse }">
    <div class="sidebar-logo">
      <el-icon :size="28" color="#fff"><Ticket /></el-icon>
      <span v-show="!collapse" class="logo-text">票务管理平台</span>
    </div>
    <el-scrollbar>
      <el-menu
        :default-active="activeMenu"
        :collapse="collapse"
        :collapse-transition="false"
        background-color="#001529"
        text-color="rgba(255,255,255,0.7)"
        active-text-color="#fff"
        router
      >
        <template v-for="menu in filteredMenus" :key="menu.id">
          <!-- 有子菜单 -->
          <el-sub-menu v-if="menu.children && menu.children.length > 0" :index="String(menu.id)">
            <template #title>
              <el-icon><component :is="menu.icon || 'Menu'" /></el-icon>
              <span>{{ menu.name }}</span>
            </template>
            <el-menu-item
              v-for="child in menu.children"
              :key="child.id"
              :index="child.path"
            >
              <el-icon><component :is="child.icon || 'Document'" /></el-icon>
              <span>{{ child.name }}</span>
            </el-menu-item>
          </el-sub-menu>
          <!-- 无子菜单 -->
          <el-menu-item v-else :index="menu.path">
            <el-icon><component :is="menu.icon || 'Menu'" /></el-icon>
            <span>{{ menu.name }}</span>
          </el-menu-item>
        </template>
      </el-menu>
    </el-scrollbar>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useUserStore } from '@/store/user'

defineProps({
  collapse: { type: Boolean, default: false }
})

const route = useRoute()
const userStore = useUserStore()

/* 当前激活的菜单项 */
const activeMenu = computed(() => route.path)

/* 过滤掉菜单管理（menu_id=3）的菜单 */
const filteredMenus = computed(() => {
  return filterMenus(userStore.menus)
})

/* 递归过滤菜单 */
function filterMenus(menus) {
  if (!menus) return []
  return menus
    .filter(menu => menu.id !== 3)
    .map(menu => {
      if (menu.children && menu.children.length > 0) {
        return { ...menu, children: filterMenus(menu.children) }
      }
      return menu
    })
}
</script>

<style scoped>
.sidebar-container {
  width: 220px;
  height: 100vh;
  background: #001529;
  position: fixed;
  left: 0;
  top: 0;
  z-index: 100;
  transition: width 0.3s;
  display: flex;
  flex-direction: column;
}

.sidebar-container.is-collapse {
  width: 64px;
}

.sidebar-logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  background: #001d3d;
  flex-shrink: 0;
}

.logo-text {
  color: #fff;
  font-size: 16px;
  font-weight: 700;
  white-space: nowrap;
  letter-spacing: 1px;
}

.el-menu {
  border-right: none;
}

:deep(.el-menu-item.is-active) {
  background: #1677ff !important;
  border-radius: 0;
}

:deep(.el-menu-item:hover) {
  background: rgba(22, 119, 255, 0.3) !important;
}

:deep(.el-sub-menu__title:hover) {
  background: rgba(22, 119, 255, 0.3) !important;
}
</style>
