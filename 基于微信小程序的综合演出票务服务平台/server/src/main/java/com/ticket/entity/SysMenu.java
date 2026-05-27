package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;
import java.util.List;

/**
 * 系统菜单实体类
 * 对应数据库表 sys_menu
 */
@Data
public class SysMenu {

    /** 菜单ID */
    private Integer id;

    /** 菜单名称 */
    private String name;

    /** 菜单路径 */
    private String path;

    /** 菜单图标 */
    private String icon;

    /** 父菜单ID（0表示顶级菜单） */
    private Integer parentId;

    /** 排序号 */
    private Integer sortNum;

    /** 菜单类型（1-目录，2-菜单，3-按钮） */
    private Integer type;

    /** 权限标识 */
    private String permission;

    /** 组件路径 */
    private String component;

    /** 状态（1-启用，0-禁用） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;

    /** 子菜单列表（非数据库字段） */
    private List<SysMenu> children;
}
