package com.ticket.mapper;

import com.ticket.entity.SysRole;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 系统角色 Mapper接口
 */
@Mapper
public interface SysRoleMapper {

    /** 分页查询角色列表 */
    List<SysRole> selectPage(@Param("name") String name);

    /** 查询所有角色 */
    List<SysRole> selectAll();

    /** 根据ID查询角色 */
    SysRole selectById(@Param("id") Integer id);

    /** 新增角色 */
    int insert(SysRole sysRole);

    /** 更新角色 */
    int updateById(SysRole sysRole);

    /** 删除角色 */
    int deleteById(@Param("id") Integer id);

    /** 删除角色的所有菜单关联 */
    int deleteRoleMenus(@Param("roleId") Integer roleId);

    /** 批量插入角色菜单关联 */
    int insertRoleMenus(@Param("roleId") Integer roleId, @Param("menuIds") List<Integer> menuIds);

    /** 查询角色关联的菜单ID列表 */
    List<Integer> selectMenuIdsByRoleId(@Param("roleId") Integer roleId);
}
