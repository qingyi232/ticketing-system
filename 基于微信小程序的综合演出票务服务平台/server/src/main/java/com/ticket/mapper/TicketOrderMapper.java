package com.ticket.mapper;

import com.ticket.entity.TicketOrder;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

/**
 * 票务订单 Mapper接口
 */
@Mapper
public interface TicketOrderMapper {

    /** 分页查询订单列表（关联活动、用户信息） */
    List<TicketOrder> selectPage(@Param("orderNo") String orderNo,
                                 @Param("status") Integer status,
                                 @Param("activityName") String activityName,
                                 @Param("userId") Integer userId);

    /** 根据ID查询订单详情 */
    TicketOrder selectById(@Param("id") Integer id);

    /** 根据订单编号查询订单 */
    TicketOrder selectByOrderNo(@Param("orderNo") String orderNo);

    /** 根据核验码查询订单 */
    TicketOrder selectByQrCode(@Param("qrCode") String qrCode);

    /** 新增订单 */
    int insert(TicketOrder order);

    /** 更新订单 */
    int updateById(TicketOrder order);

    /** 更新订单状态 */
    int updateStatus(@Param("id") Integer id, @Param("status") Integer status);

    /** 删除订单 */
    int deleteById(@Param("id") Integer id);

    /** 查询订单总数 */
    int selectCount();

    /** 查询今日销售额 */
    BigDecimal selectTodaySales();

    /** 查询本周销售额 */
    BigDecimal selectWeekSales();

    /** 查询本月销售额 */
    BigDecimal selectMonthSales();

    /** 查询最近7天每日订单数量趋势 */
    List<Map<String, Object>> selectOrderCountTrend();

    /** 查询最近7天每日收入 */
    List<Map<String, Object>> selectRevenueTrend();

    /** 查询订单状态分布 */
    List<Map<String, Object>> selectStatusDistribution();

    /** 根据用户ID查询订单列表 */
    List<TicketOrder> selectByUserId(@Param("userId") Integer userId, @Param("status") Integer status);

    /** 查询超时未支付的订单（用于定时释放座位） */
    List<TicketOrder> selectExpiredUnpaid(@Param("minutes") int minutes);
}
