package com.ticket.controller;

import com.ticket.service.ActivityService;
import com.ticket.service.TicketOrderService;
import com.ticket.service.WxUserService;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.math.BigDecimal;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 仪表盘 控制器
 * 提供后台管理系统首页的各类统计数据接口
 */
@RestController
@RequestMapping("/dashboard")
public class DashboardController {

    @Autowired
    private TicketOrderService ticketOrderService;

    @Autowired
    private ActivityService activityService;

    @Autowired
    private WxUserService wxUserService;

    /**
     * 获取概览统计数据
     * 包含：今日/本周/本月销售额、订单总数、活动总数、用户总数
     */
    @GetMapping("/overview")
    public Result<Map<String, Object>> overview() {
        Map<String, Object> data = new HashMap<>();
        data.put("todaySales", ticketOrderService.getTodaySales());
        data.put("weekSales", ticketOrderService.getWeekSales());
        data.put("monthSales", ticketOrderService.getMonthSales());
        data.put("orderCount", ticketOrderService.getCount());
        data.put("activityCount", activityService.getCount());
        data.put("userCount", wxUserService.getCount());
        return Result.success(data);
    }

    /**
     * 获取最近7天订单数量趋势
     * 返回每日的日期和订单数量
     */
    @GetMapping("/orderCountTrend")
    public Result<List<Map<String, Object>>> orderCountTrend() {
        return Result.success(ticketOrderService.getOrderCountTrend());
    }

    /**
     * 获取活动类型分布统计
     * 按分类统计活动数量
     */
    @GetMapping("/activityTypeDistribution")
    public Result<List<Map<String, Object>>> activityTypeDistribution() {
        return Result.success(activityService.getCountByCategory());
    }

    /**
     * 获取票房排行榜（前10名）
     * 按销售额排序的活动排行
     */
    @GetMapping("/salesRanking")
    public Result<List<Map<String, Object>>> salesRanking() {
        return Result.success(activityService.getSalesRanking());
    }

    /**
     * 获取用户增长趋势（最近30天）
     * 返回每日的日期和新增用户数
     */
    @GetMapping("/userGrowthTrend")
    public Result<List<Map<String, Object>>> userGrowthTrend() {
        return Result.success(wxUserService.getUserGrowth());
    }

    /**
     * 获取订单状态分布
     * 按订单状态统计数量
     */
    @GetMapping("/orderStatusDistribution")
    public Result<List<Map<String, Object>>> orderStatusDistribution() {
        return Result.success(ticketOrderService.getStatusDistribution());
    }

    /**
     * 获取最近7天收入趋势
     * 返回每日的日期和收入金额
     */
    @GetMapping("/revenueTrend")
    public Result<List<Map<String, Object>>> revenueTrend() {
        return Result.success(ticketOrderService.getRevenueTrend());
    }
}
