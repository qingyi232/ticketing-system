package com.ticket.service;

import com.ticket.entity.SysRole;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 系统角色 服务接口
 */
public interface SysRoleService {

    /** 分页查询角色列表 */
    PageResult<SysRole> findPage(String name, Integer pageNum, Integer pageSize);

    /** 查询所有角色 */
    List<SysRole> findAll();

    /** 根据ID查询角色 */
    SysRole findById(Integer id);

    /** 新增角色 */
    void add(SysRole sysRole);

    /** 更新角色 */
    void update(SysRole sysRole);

    /** 删除角色 */
    void delete(Integer id);

    /** 为角色分配菜单 */
    void assignMenus(Integer roleId, List<Integer> menuIds);

    /** 查询角色的菜单ID列表 */
    List<Integer> findMenuIds(Integer roleId);
}
