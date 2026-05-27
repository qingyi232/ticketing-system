/* 路由配置 - 包含静态路由和动态路由加载 */
import { createRouter, createWebHistory } from 'vue-router'
import { getToken } from '@/utils/auth'
import { useUserStore } from '@/store/user'

/* 路由组件映射表 - 将后端返回的路径映射到实际组件 */
const viewModules = {
  'dashboard/index': () => import('@/views/dashboard/index.vue'),
  'system/Menu': () => import('@/views/system/Menu.vue'),
  'system/Role': () => import('@/views/system/Role.vue'),
  'system/User': () => import('@/views/system/User.vue'),
  'activity/List': () => import('@/views/activity/List.vue'),
  'activity/Category': () => import('@/views/activity/Category.vue'),
  'venue/List': () => import('@/views/venue/List.vue'),
  'session/List': () => import('@/views/session/List.vue'),
  'session/Ticket': () => import('@/views/session/Ticket.vue'),
  'session/Seat': () => import('@/views/session/Seat.vue'),
  'order/List': () => import('@/views/order/List.vue'),
  'order/Verify': () => import('@/views/order/Verify.vue'),
  'wxuser/List': () => import('@/views/wxuser/List.vue'),
  'content/Review': () => import('@/views/content/Review.vue'),
  'content/Banner': () => import('@/views/content/Banner.vue'),
  'content/HotSearch': () => import('@/views/content/HotSearch.vue'),
  'content/Feedback': () => import('@/views/content/Feedback.vue'),
  'profile/index': () => import('@/views/profile/index.vue')
}

/* 静态路由 */
const staticRoutes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/login/index.vue'),
    meta: { title: '登录' }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/register/index.vue'),
    meta: { title: '注册' }
  },
  {
    path: '/404',
    name: 'NotFound',
    component: () => import('@/views/login/index.vue'),
    meta: { title: '页面不存在' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes: staticRoutes
})

/* 是否已加载动态路由的标记 */
let dynamicRoutesLoaded = false

/* 将菜单树转换为路由配置 */
function generateRoutes(menus) {
  const routes = []
  menus.forEach(menu => {
    if (menu.children && menu.children.length > 0) {
      menu.children.forEach(child => {
        if (child.component && viewModules[child.component]) {
          routes.push({
            path: child.path,
            name: child.path,
            component: viewModules[child.component],
            meta: { title: child.name, icon: child.icon }
          })
        }
      })
    } else if (menu.component && viewModules[menu.component]) {
      routes.push({
        path: menu.path,
        name: menu.path,
        component: viewModules[menu.component],
        meta: { title: menu.name, icon: menu.icon }
      })
    }
  })
  return routes
}

/* 加载动态路由 */
export async function loadDynamicRoutes() {
  const userStore = useUserStore()
  try {
    const menus = await userStore.fetchMenus()
    const dynamicRoutes = generateRoutes(menus)

    /* 添加布局路由，将动态路由作为子路由 */
    const layoutRoute = {
      path: '/',
      name: 'Layout',
      component: () => import('@/views/layout/index.vue'),
      redirect: '/dashboard',
      children: [
        ...dynamicRoutes,
        /* 个人中心路由（所有用户都可访问） */
        {
          path: '/profile',
          name: 'Profile',
          component: () => import('@/views/profile/index.vue'),
          meta: { title: '个人中心', icon: 'User' }
        }
      ]
    }

    router.addRoute(layoutRoute)
    /* 添加兜底路由 */
    router.addRoute({ path: '/:pathMatch(.*)*', redirect: '/404' })
    dynamicRoutesLoaded = true
    return true
  } catch (error) {
    console.error('加载动态路由失败:', error)
    return false
  }
}

/* 重置路由（退出登录时调用） */
export function resetRouter() {
  dynamicRoutesLoaded = false
  const newRouter = createRouter({
    history: createWebHistory(),
    routes: staticRoutes
  })
  router.matcher = newRouter.matcher
}

/* 路由守卫 */
router.beforeEach(async (to, from, next) => {
  const token = getToken()
  /* 设置页面标题 */
  document.title = to.meta.title ? `${to.meta.title} - 票务管理平台` : '综合演出票务管理平台'

  if (token) {
    if (to.path === '/login' || to.path === '/register') {
      next('/')
    } else {
      if (!dynamicRoutesLoaded) {
        /* 首次进入，加载用户信息和动态路由 */
        const userStore = useUserStore()
        try {
          await userStore.fetchUserInfo()
          await loadDynamicRoutes()
          next({ ...to, replace: true })
        } catch (error) {
          /* 加载失败，清除 token 跳转登录 */
          userStore.logout()
          next('/login')
        }
      } else {
        next()
      }
    }
  } else {
    /* 未登录，白名单页面直接放行 */
    const whiteList = ['/login', '/register']
    if (whiteList.includes(to.path)) {
      next()
    } else {
      next('/login')
    }
  }
})

export default router
