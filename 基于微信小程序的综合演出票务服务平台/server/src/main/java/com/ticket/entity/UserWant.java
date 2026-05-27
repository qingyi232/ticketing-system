package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.math.BigDecimal;
import java.util.Date;

/**
 * 用户想看实体类
 * 对应数据库表 user_want
 */
@Data
public class UserWant {

    /** 主键ID */
    private Integer id;

    /** 用户ID */
    private Integer userId;

    /** 活动ID */
    private Integer activityId;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 活动名称（非数据库字段） */
    private String activityName;

    /** 活动封面图（非数据库字段） */
    private String activityCoverImage;

    /** 活动开始时间（非数据库字段） */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date activityStartTime;

    /** 活动最低价格（非数据库字段） */
    private BigDecimal activityMinPrice;

    /** 活动城市（非数据库字段） */
    private String activityCity;

    /** 活动地址（非数据库字段） */
    private String activityAddress;

    /** 活动场馆名称（非数据库字段） */
    private String activityVenueName;
}
