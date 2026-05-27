package com.ticket.controller;

import com.ticket.entity.SysMenu;
import com.ticket.service.SysMenuService;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 系统菜单 控制器
 * 提供菜单的增删改查和树形结构查询接口
 */
@RestController
@RequestMapping("/sysMenu")
public class SysMenuController {

    @Autowired
    private SysMenuService sysMenuService;

    /**
     * 查询所有菜单列表
     */
    @GetMapping("/list")
    public Result<List<SysMenu>> list() {
        return Result.success(sysMenuService.findAll());
    }

    /**
     * 查询菜单树形结构
     */
    @GetMapping("/tree")
    public Result<List<SysMenu>> tree() {
        return Result.success(sysMenuService.findTree());
    }

    /**
     * 根据角色ID查询菜单树
     *
     * @param roleId 角色ID
     */
    @GetMapping("/tree/{roleId}")
    public Result<List<SysMenu>> treeByRoleId(@PathVariable Integer roleId) {
        return Result.success(sysMenuService.findTreeByRoleId(roleId));
    }

    /**
     * 根据ID查询菜单详情
     *
     * @param id 菜单ID
     */
    @GetMapping("/detail/{id}")
    public Result<SysMenu> detail(@PathVariable Integer id) {
        return Result.success(sysMenuService.findById(id));
    }

    /**
     * 新增菜单
     *
     * @param sysMenu 菜单信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody SysMenu sysMenu) {
        sysMenuService.add(sysMenu);
        return Result.success();
    }

    /**
     * 更新菜单
     *
     * @param sysMenu 菜单信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody SysMenu sysMenu) {
        sysMenuService.update(sysMenu);
        return Result.success();
    }

    /**
     * 删除菜单（同时删除子菜单）
     *
     * @param id 菜单ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        sysMenuService.delete(id);
        return Result.success();
    }
}
