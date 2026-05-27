package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 活动分类实体类
 * 对应数据库表 activity_category
 */
@Data
public class ActivityCategory {

    /** 分类ID */
    private Integer id;

    /** 分类名称 */
    private String name;

    /** 分类图标 */
    private String icon;

    /** 排序号 */
    private Integer sortOrder;

    /** 状态（1-启用，0-禁用） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;
}
