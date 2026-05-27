package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;
import java.util.List;

/**
 * 系统角色实体类
 * 对应数据库表 sys_role
 */
@Data
public class SysRole {

    /** 角色ID */
    private Integer id;

    /** 角色名称 */
    private String name;

    /** 角色标识 */
    private String code;

    /** 角色描述 */
    private String description;

    /** 状态（1-启用，0-禁用） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;

    /** 角色拥有的菜单ID列表（非数据库字段） */
    private List<Integer> menuIds;
}
