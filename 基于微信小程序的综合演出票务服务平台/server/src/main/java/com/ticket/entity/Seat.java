package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 座位实体类
 * 对应数据库表 seat
 */
@Data
public class Seat {

    /** 座位ID */
    private Integer id;

    /** 场次ID */
    private Integer sessionId;

    /** 区域名称 */
    private String area;

    /** 排号 */
    private String rowNum;

    /** 座位号 */
    private String seatNum;

    /** 座位状态（0-可选，1-已锁定，2-已售出） */
    private Integer status;

    /** 票种ID */
    private Integer ticketTypeId;

    /** 关联订单ID */
    private Integer orderId;

    /** 票种名称（非数据库字段） */
    private String ticketTypeName;

    /** 票种价格（非数据库字段） */
    private java.math.BigDecimal ticketPrice;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;
}
