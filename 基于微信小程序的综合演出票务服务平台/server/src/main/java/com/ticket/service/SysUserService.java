package com.ticket.service;

import com.ticket.entity.SysUser;
import com.ticket.utils.PageResult;

/**
 * 系统用户 服务接口
 */
public interface SysUserService {

    /** 分页查询用户列表 */
    PageResult<SysUser> findPage(String username, String realName, Integer pageNum, Integer pageSize);

    /** 根据ID查询用户 */
    SysUser findById(Integer id);

    /** 管理员登录 */
    SysUser login(String username, String password);

    /** 管理员注册 */
    void register(SysUser sysUser);

    /** 新增用户 */
    void add(SysUser sysUser);

    /** 更新用户 */
    void update(SysUser sysUser);

    /** 删除用户 */
    void delete(Integer id);

    /** 修改密码 */
    void changePassword(Integer id, String oldPassword, String newPassword);

    /** 更新头像 */
    void updateAvatar(Integer id, String avatar);
}
