package com.ticket.mapper;

import com.ticket.entity.SysMenu;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 系统菜单 Mapper接口
 */
@Mapper
public interface SysMenuMapper {

    /** 查询所有菜单 */
    List<SysMenu> selectAll();

    /** 根据ID查询菜单 */
    SysMenu selectById(@Param("id") Integer id);

    /** 根据角色ID查询菜单列表 */
    List<SysMenu> selectByRoleId(@Param("roleId") Integer roleId);

    /** 查询顶级菜单（parentId=0） */
    List<SysMenu> selectTopMenus();

    /** 根据父ID查询子菜单 */
    List<SysMenu> selectByParentId(@Param("parentId") Integer parentId);

    /** 新增菜单 */
    int insert(SysMenu sysMenu);

    /** 更新菜单 */
    int updateById(SysMenu sysMenu);

    /** 删除菜单 */
    int deleteById(@Param("id") Integer id);

    /** 根据父ID删除子菜单 */
    int deleteByParentId(@Param("parentId") Integer parentId);
}
