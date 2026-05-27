package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 系统用户实体类（管理员）
 * 对应数据库表 sys_user
 */
@Data
public class SysUser {

    /** 用户ID */
    private Integer id;

    /** 用户名 */
    private String username;

    /** 密码（MD5加密） */
    private String password;

    /** 真实姓名 */
    private String realName;

    /** 头像地址 */
    private String avatar;

    /** 手机号 */
    private String phone;

    /** 邮箱 */
    private String email;

    /** 角色ID */
    private Integer roleId;

    /** 状态（1-启用，0-禁用） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;

    /** 角色名称（非数据库字段） */
    private String roleName;

    /** JWT令牌（非数据库字段） */
    private String token;
}
