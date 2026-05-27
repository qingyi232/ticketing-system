package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.math.BigDecimal;
import java.util.Date;

/**
 * 票种实体类
 * 对应数据库表 ticket_type
 */
@Data
public class TicketType {

    /** 票种ID */
    private Integer id;

    /** 活动ID */
    private Integer activityId;

    /** 场次ID */
    private Integer sessionId;

    /** 票种名称（如：VIP票、普通票） */
    private String name;

    /** 票价 */
    private BigDecimal price;

    /** 总数量 */
    private Integer totalCount;

    /** 剩余数量 */
    private Integer remainCount;

    /** 状态（1-可售，0-停售） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;
}
