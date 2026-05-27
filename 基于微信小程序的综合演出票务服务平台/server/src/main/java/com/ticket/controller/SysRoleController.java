package com.ticket.controller;

import com.ticket.entity.SysRole;
import com.ticket.service.SysRoleService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

/**
 * 系统角色 控制器
 * 提供角色的增删改查和菜单分配接口
 */
@RestController
@RequestMapping("/sysRole")
public class SysRoleController {

    @Autowired
    private SysRoleService sysRoleService;

    /**
     * 分页查询角色列表
     *
     * @param name     角色名称（模糊查询）
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<SysRole>> page(
            @RequestParam(required = false) String name,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(sysRoleService.findPage(name, pageNum, pageSize));
    }

    /**
     * 查询所有角色列表
     */
    @GetMapping("/list")
    public Result<List<SysRole>> list() {
        return Result.success(sysRoleService.findAll());
    }

    /**
     * 根据ID查询角色详情
     *
     * @param id 角色ID
     */
    @GetMapping("/detail/{id}")
    public Result<SysRole> detail(@PathVariable Integer id) {
        return Result.success(sysRoleService.findById(id));
    }

    /**
     * 新增角色
     *
     * @param sysRole 角色信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody SysRole sysRole) {
        sysRoleService.add(sysRole);
        return Result.success();
    }

    /**
     * 更新角色
     *
     * @param sysRole 角色信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody SysRole sysRole) {
        sysRoleService.update(sysRole);
        return Result.success();
    }

    /**
     * 删除角色
     *
     * @param id 角色ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        sysRoleService.delete(id);
        return Result.success();
    }

    /**
     * 为角色分配菜单
     *
     * @param params 包含roleId和menuIds
     */
    @PostMapping("/assignMenus")
    public Result<?> assignMenus(@RequestBody Map<String, Object> params) {
        Integer roleId = (Integer) params.get("roleId");
        @SuppressWarnings("unchecked")
        List<Integer> menuIds = (List<Integer>) params.get("menuIds");
        sysRoleService.assignMenus(roleId, menuIds);
        return Result.success();
    }

    /**
     * 查询角色的菜单ID列表
     *
     * @param roleId 角色ID
     */
    @GetMapping("/menuIds/{roleId}")
    public Result<List<Integer>> menuIds(@PathVariable Integer roleId) {
        return Result.success(sysRoleService.findMenuIds(roleId));
    }
}
