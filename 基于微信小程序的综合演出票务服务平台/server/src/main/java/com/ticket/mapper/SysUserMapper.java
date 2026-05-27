package com.ticket.mapper;

import com.ticket.entity.SysUser;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 系统用户 Mapper接口
 */
@Mapper
public interface SysUserMapper {

    /** 分页查询用户列表（带角色名称） */
    List<SysUser> selectPage(@Param("username") String username, @Param("realName") String realName);

    /** 根据ID查询用户（带角色名称） */
    SysUser selectById(@Param("id") Integer id);

    /** 根据用户名查询用户 */
    SysUser selectByUsername(@Param("username") String username);

    /** 新增用户 */
    int insert(SysUser sysUser);

    /** 更新用户 */
    int updateById(SysUser sysUser);

    /** 删除用户 */
    int deleteById(@Param("id") Integer id);

    /** 更新密码 */
    int updatePassword(@Param("id") Integer id, @Param("password") String password);

    /** 更新头像 */
    int updateAvatar(@Param("id") Integer id, @Param("avatar") String avatar);

    /** 查询用户总数 */
    int selectCount();
}
