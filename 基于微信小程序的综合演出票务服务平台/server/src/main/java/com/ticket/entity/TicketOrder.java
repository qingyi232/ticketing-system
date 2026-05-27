package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.math.BigDecimal;
import java.util.Date;

/**
 * 票务订单实体类
 * 对应数据库表 ticket_order
 */
@Data
public class TicketOrder {

    /** 订单ID */
    private Integer id;

    /** 订单编号 */
    private String orderNo;

    /** 微信用户ID */
    private Integer userId;

    /** 活动ID */
    private Integer activityId;

    /** 场次ID */
    private Integer sessionId;

    /** 票种ID */
    private Integer ticketTypeId;

    /** 购买数量 */
    private Integer quantity;

    /** 单价 */
    private BigDecimal unitPrice;

    /** 总金额 */
    private BigDecimal totalAmount;

    /** 订单状态（0-待支付，1-已支付，2-已核销，3-已退款，4-已取消，5-退款审核中） */
    private Integer status;

    /** 联系人姓名 */
    private String contactName;

    /** 联系人手机号 */
    private String contactPhone;

    /** 座位信息 */
    private String seatInfo;

    /** 支付时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date payTime;

    /** 核销时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date verifyTime;

    /** 退款时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date refundTime;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;

    /** 活动名称（非数据库字段） */
    private String activityName;

    /** 活动封面图（非数据库字段） */
    private String activityCoverImage;

    /** 场次名称（非数据库字段） */
    private String sessionName;

    /** 票种名称（非数据库字段） */
    private String ticketTypeName;

    /** 用户昵称（非数据库字段） */
    private String userNickname;

    /** 用户手机号（非数据库字段） */
    private String userPhone;

    /** 核验码（用于入场二维码核销） */
    private String qrCode;

    /** 选座ID列表，逗号分隔（非数据库字段，下单时传入） */
    private String seatIds;
}
