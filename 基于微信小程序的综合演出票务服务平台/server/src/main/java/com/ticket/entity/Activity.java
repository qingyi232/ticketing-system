package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.math.BigDecimal;
import java.util.Date;

/**
 * 演出活动实体类
 * 对应数据库表 activity
 */
@Data
public class Activity {

    /** 活动ID */
    private Integer id;

    /** 活动名称 */
    private String name;

    /** 活动分类ID */
    private Integer categoryId;

    /** 场馆ID */
    private Integer venueId;

    /** 活动封面图 */
    private String coverImage;

    /** 活动轮播图（多张用逗号分隔） */
    private String images;

    /** 艺人/演出者 */
    private String artist;

    /** 城市 */
    private String city;

    /** 详细地址 */
    private String address;

    /** 活动描述 */
    private String description;

    /** 最低价格 */
    private BigDecimal minPrice;

    /** 最高价格 */
    private BigDecimal maxPrice;

    /** 演出开始时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date startTime;

    /** 演出结束时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date endTime;

    /** 是否有座位图（0-无，1-有） */
    private Integer hasSeat;

    /** 状态（0-下架，1-上架，2-已结束） */
    private Integer status;

    /** 浏览量 */
    private Integer viewCount;

    /** 想看人数 */
    private Integer wantCount;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;

    /** 分类名称（非数据库字段） */
    private String categoryName;

    /** 场馆名称（非数据库字段） */
    private String venueName;

    /** 场馆地址（非数据库字段） */
    private String venueAddress;
}
