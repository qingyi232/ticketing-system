package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 评价实体类
 * 对应数据库表 review
 */
@Data
public class Review {

    /** 评价ID */
    private Integer id;

    /** 用户ID */
    private Integer userId;

    /** 活动ID */
    private Integer activityId;

    /** 订单ID */
    private Integer orderId;

    /** 评分（1-5） */
    private Integer rating;

    /** 评价内容 */
    private String content;

    /** 评价图片（多张用逗号分隔） */
    private String images;

    /** 状态（1-显示，0-隐藏） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;

    /** 用户昵称（非数据库字段） */
    private String userNickname;

    /** 用户头像（非数据库字段） */
    private String userAvatar;

    /** 活动名称（非数据库字段） */
    private String activityName;
}
