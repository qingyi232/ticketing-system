package com.ticket.service;

import com.ticket.entity.TicketOrder;
import com.ticket.utils.PageResult;

import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

/**
 * 票务订单 服务接口
 */
public interface TicketOrderService {

    /** 分页查询订单列表 */
    PageResult<TicketOrder> findPage(String orderNo, Integer status, String activityName, Integer userId, Integer pageNum, Integer pageSize);

    /** 根据ID查询订单详情 */
    TicketOrder findById(Integer id);

    /** 创建订单 */
    TicketOrder createOrder(TicketOrder order);

    /** 支付订单（待支付 → 已支付） */
    void payOrder(Integer id);

    /** 核销订单 */
    void verifyOrder(Integer id);

    /** 根据核验码核销订单 */
    TicketOrder verifyByCode(String qrCode);

    /** 用户申请退款（状态变为退款审核中） */
    void applyRefund(Integer id);

    /** 管理员审批通过退款（实际执行退款） */
    void approveRefund(Integer id);

    /** 管理员驳回退款申请（恢复为已支付） */
    void rejectRefund(Integer id);

    /** 取消订单 */
    void cancelOrder(Integer id);

    /** 查询订单总数 */
    int getCount();

    /** 查询今日销售额 */
    BigDecimal getTodaySales();

    /** 查询本周销售额 */
    BigDecimal getWeekSales();

    /** 查询本月销售额 */
    BigDecimal getMonthSales();

    /** 查询最近7天订单数量趋势 */
    List<Map<String, Object>> getOrderCountTrend();

    /** 查询最近7天收入趋势 */
    List<Map<String, Object>> getRevenueTrend();

    /** 查询订单状态分布 */
    List<Map<String, Object>> getStatusDistribution();

    /** 根据用户ID查询订单列表 */
    List<TicketOrder> findByUserId(Integer userId, Integer status);
}
