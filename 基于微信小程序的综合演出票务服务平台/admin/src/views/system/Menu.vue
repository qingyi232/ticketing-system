<template>
  <!-- 菜单管理 - 树形表格 -->
  <div class="page-container">
    <div class="table-card">
      <div class="table-header">
        <h3>菜单管理</h3>
        <el-button type="primary" @click="handleAdd(null)">
          <el-icon><Plus /></el-icon>新增菜单
        </el-button>
      </div>
      <el-table :data="menuList" row-key="id" border default-expand-all :tree-props="{ children: 'children' }">
        <el-table-column prop="name" label="菜单名称" />
        <el-table-column prop="icon" label="图标">
          <template #default="{ row }">
            <el-icon v-if="row.icon"><component :is="row.icon" /></el-icon>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="path" label="路由路径" />
        <el-table-column prop="component" label="组件路径" />
        <el-table-column prop="sortNum" label="排序" />
        <el-table-column prop="type" label="类型">
          <template #default="{ row }">
            <el-tag v-if="row.type === 0" type="primary">目录</el-tag>
            <el-tag v-else-if="row.type === 1" type="success">菜单</el-tag>
            <el-tag v-else type="info">按钮</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleAdd(row)">新增</el-button>
            <el-button type="primary" link @click="handleEdit(row)">编辑</el-button>
            <el-popconfirm title="确定删除该菜单吗？" @confirm="handleDelete(row)">
              <template #reference>
                <el-button type="danger" link>删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 新增/编辑对话框 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="550px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="90px">
        <el-form-item label="上级菜单">
          <el-tree-select
            v-model="form.parentId"
            :data="menuTreeOptions"
            :props="{ label: 'name', value: 'id', children: 'children' }"
            placeholder="请选择上级菜单（留空为顶级）"
            check-strictly
            clearable
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="菜单类型" prop="type">
          <el-radio-group v-model="form.type">
            <el-radio :value="0">目录</el-radio>
            <el-radio :value="1">菜单</el-radio>
            <el-radio :value="2">按钮</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="菜单名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入菜单名称" />
        </el-form-item>
        <el-form-item label="图标" prop="icon">
          <el-input v-model="form.icon" placeholder="请输入图标名称，如 HomeFilled">
            <template #prefix>
              <el-icon v-if="form.icon"><component :is="form.icon" /></el-icon>
            </template>
          </el-input>
        </el-form-item>
        <el-form-item label="权限标识" prop="permission">
          <el-input v-model="form.permission" placeholder="请输入权限标识" />
        </el-form-item>
        <el-form-item label="路由路径" prop="path">
          <el-input v-model="form.path" placeholder="请输入路由路径，如 /dashboard" />
        </el-form-item>
        <el-form-item label="组件路径" prop="component">
          <el-input v-model="form.component" placeholder="请输入组件路径，如 dashboard/index" />
        </el-form-item>
        <el-form-item label="排序" prop="sortNum">
          <el-input-number v-model="form.sortNum" :min="0" :max="999" />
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
import { getMenuList, addMenu, updateMenu, deleteMenu } from '@/api/menu'
import { ElMessage } from 'element-plus'

const menuList = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新增菜单')
const formRef = ref(null)
const isEdit = ref(false)

const form = ref({
  id: null,
  parentId: 0,
  name: '',
  icon: '',
  path: '',
  component: '',
  permission: '',
  type: 1,
  sortNum: 0
})

const rules = {
  name: [{ required: true, message: '请输入菜单名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择菜单类型', trigger: 'change' }]
}

/* 过滤掉菜单管理（id=3）后的菜单列表 */
const filteredMenuList = computed(() => {
  return filterById(menuList.value, 3)
})

/* 菜单树选项（用于上级菜单选择） */
const menuTreeOptions = computed(() => {
  return [{ id: 0, name: '顶级菜单', children: filteredMenuList.value }]
})

/* 递归过滤指定 ID 的菜单 */
function filterById(list, id) {
  if (!list) return []
  return list.filter(item => item.id !== id).map(item => {
    if (item.children && item.children.length > 0) {
      return { ...item, children: filterById(item.children, id) }
    }
    return item
  })
}

/* 加载菜单列表 */
async function loadData() {
  try {
    const res = await getMenuList()
    /* 过滤掉菜单管理 */
    menuList.value = filterById(res.data || [], 3)
  } catch (e) {
    console.error('加载菜单列表失败:', e)
  }
}

/* 新增菜单 */
function handleAdd(row) {
  isEdit.value = false
  dialogTitle.value = '新增菜单'
  form.value = {
    id: null,
    parentId: row ? row.id : 0,
    name: '',
    icon: '',
    path: '',
    component: '',
    permission: '',
    type: 1,
    sortNum: 0
  }
  dialogVisible.value = true
}

/* 编辑菜单 */
function handleEdit(row) {
  isEdit.value = true
  dialogTitle.value = '编辑菜单'
  form.value = { ...row }
  dialogVisible.value = true
}

/* 删除菜单 */
async function handleDelete(row) {
  try {
    await deleteMenu(row.id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    console.error('删除失败:', e)
  }
}

/* 提交表单 */
function handleSubmit() {
  formRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      if (isEdit.value) {
        await updateMenu(form.value)
        ElMessage.success('更新成功')
      } else {
        await addMenu(form.value)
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
