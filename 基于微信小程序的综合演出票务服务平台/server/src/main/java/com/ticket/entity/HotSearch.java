package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 热门搜索实体类
 * 对应数据库表 hot_search
 */
@Data
public class HotSearch {

    /** 热搜ID */
    private Integer id;

    /** 搜索关键词 */
    private String keyword;

    /** 搜索次数 */
    private Integer searchCount;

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
