package com.ticket.service;

import com.ticket.entity.SysMenu;

import java.util.List;

/**
 * 系统菜单 服务接口
 */
public interface SysMenuService {

    /** 查询所有菜单 */
    List<SysMenu> findAll();

    /** 查询菜单树结构 */
    List<SysMenu> findTree();

    /** 根据角色ID查询菜单树 */
    List<SysMenu> findTreeByRoleId(Integer roleId);

    /** 根据ID查询菜单 */
    SysMenu findById(Integer id);

    /** 新增菜单 */
    void add(SysMenu sysMenu);

    /** 更新菜单 */
    void update(SysMenu sysMenu);

    /** 删除菜单 */
    void delete(Integer id);
}
