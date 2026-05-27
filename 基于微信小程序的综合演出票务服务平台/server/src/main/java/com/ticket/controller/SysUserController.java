package com.ticket.controller;

import com.ticket.entity.SysUser;
import com.ticket.service.SysUserService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

/**
 * 系统用户 控制器
 * 提供管理员的登录、注册、增删改查、密码修改、头像上传等接口
 */
@RestController
@RequestMapping("/sysUser")
public class SysUserController {

    @Autowired
    private SysUserService sysUserService;

    /**
     * 管理员登录
     *
     * @param params 包含username和password
     */
    @PostMapping("/login")
    public Result<SysUser> login(@RequestBody Map<String, String> params) {
        String username = params.get("username");
        String password = params.get("password");
        try {
            SysUser user = sysUserService.login(username, password);
            return Result.success("登录成功", user);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 管理员注册
     *
     * @param sysUser 用户信息
     */
    @PostMapping("/register")
    public Result<?> register(@RequestBody SysUser sysUser) {
        try {
            sysUserService.register(sysUser);
            return Result.success("注册成功", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 分页查询用户列表
     *
     * @param username 用户名（模糊查询）
     * @param realName 真实姓名（模糊查询）
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<SysUser>> page(
            @RequestParam(required = false) String username,
            @RequestParam(required = false) String realName,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(sysUserService.findPage(username, realName, pageNum, pageSize));
    }

    /**
     * 根据ID查询用户详情
     *
     * @param id 用户ID
     */
    @GetMapping("/detail/{id}")
    public Result<SysUser> detail(@PathVariable Integer id) {
        SysUser user = sysUserService.findById(id);
        if (user != null) {
            user.setPassword(null);
        }
        return Result.success(user);
    }

    /**
     * 新增用户
     *
     * @param sysUser 用户信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody SysUser sysUser) {
        try {
            sysUserService.add(sysUser);
            return Result.success();
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 更新用户信息
     *
     * @param sysUser 用户信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody SysUser sysUser) {
        sysUserService.update(sysUser);
        return Result.success();
    }

    /**
     * 删除用户
     *
     * @param id 用户ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        sysUserService.delete(id);
        return Result.success();
    }

    /**
     * 修改密码
     *
     * @param params 包含id、oldPassword、newPassword
     */
    @PutMapping("/changePassword")
    public Result<?> changePassword(@RequestBody Map<String, String> params) {
        Integer id = Integer.parseInt(params.get("id"));
        String oldPassword = params.get("oldPassword");
        String newPassword = params.get("newPassword");
        try {
            sysUserService.changePassword(id, oldPassword, newPassword);
            return Result.success("密码修改成功", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 更新头像
     *
     * @param params 包含id和avatar
     */
    @PutMapping("/updateAvatar")
    public Result<?> updateAvatar(@RequestBody Map<String, String> params) {
        Integer id = Integer.parseInt(params.get("id"));
        String avatar = params.get("avatar");
        sysUserService.updateAvatar(id, avatar);
        return Result.success();
    }
}
