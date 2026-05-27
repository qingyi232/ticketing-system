package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 演出场馆实体类
 * 对应数据库表 venue
 */
@Data
public class Venue {

    /** 场馆ID */
    private Integer id;

    /** 场馆名称 */
    private String name;

    /** 场馆地址 */
    private String address;

    /** 场馆图片 */
    private String image;

    /** 联系电话 */
    private String phone;

    /** 场馆容量 */
    private Integer capacity;

    /** 场馆描述 */
    private String description;

    /** 状态（1-启用，0-禁用） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;
}
