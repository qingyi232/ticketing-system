package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 轮播图实体类
 * 对应数据库表 banner
 */
@Data
public class Banner {

    /** 轮播图ID */
    private Integer id;

    /** 标题 */
    private String title;

    /** 图片地址 */
    private String image;

    /** 链接类型 */
    private Integer linkType;

    /** 链接ID */
    private Integer linkId;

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
