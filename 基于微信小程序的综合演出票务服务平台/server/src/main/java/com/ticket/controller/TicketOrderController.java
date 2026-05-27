package com.ticket.controller;

import com.ticket.entity.TicketOrder;
import com.ticket.service.TicketOrderService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 票务订单 控制器
 * 提供订单的列表查询、详情、核销、退款、统计等接口
 */
@RestController
@RequestMapping("/ticketOrder")
public class TicketOrderController {

    @Autowired
    private TicketOrderService ticketOrderService;

    /**
     * 分页查询订单列表
     *
     * @param orderNo      订单编号（模糊查询）
     * @param status       订单状态
     * @param activityName 活动名称（模糊查询）
     * @param userId       用户ID
     * @param pageNum      页码
     * @param pageSize     每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<TicketOrder>> page(
            @RequestParam(required = false) String orderNo,
            @RequestParam(required = false) Integer status,
            @RequestParam(required = false) String activityName,
            @RequestParam(required = false) Integer userId,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(ticketOrderService.findPage(orderNo, status, activityName, userId, pageNum, pageSize));
    }

    /**
     * 根据ID查询订单详情
     *
     * @param id 订单ID
     */
    @GetMapping("/detail/{id}")
    public Result<TicketOrder> detail(@PathVariable Integer id) {
        return Result.success(ticketOrderService.findById(id));
    }

    /**
     * 创建订单（小程序端下单）
     *
     * @param order 订单信息
     */
    @PostMapping("/create")
    public Result<TicketOrder> create(@RequestBody TicketOrder order) {
        try {
            TicketOrder createdOrder = ticketOrderService.createOrder(order);
            return Result.success("下单成功", createdOrder);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 支付订单（模拟支付，待支付 → 已支付）
     *
     * @param id 订单ID
     */
    @PutMapping("/pay/{id}")
    public Result<?> pay(@PathVariable Integer id) {
        try {
            ticketOrderService.payOrder(id);
            return Result.success("支付成功", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 核销订单
     *
     * @param id 订单ID
     */
    @PutMapping("/verify/{id}")
    public Result<?> verify(@PathVariable Integer id) {
        try {
            ticketOrderService.verifyOrder(id);
            return Result.success("核销成功", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 通过核验码核销订单（扫码核销）
     *
     * @param code 核验码
     */
    @PutMapping("/verifyByCode/{code}")
    public Result<TicketOrder> verifyByCode(@PathVariable String code) {
        try {
            TicketOrder order = ticketOrderService.verifyByCode(code);
            return Result.success("核销成功", order);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 用户申请退款（进入退款审核中状态）
     *
     * @param id 订单ID
     */
    @PutMapping("/refund/{id}")
    public Result<?> applyRefund(@PathVariable Integer id) {
        try {
            ticketOrderService.applyRefund(id);
            return Result.success("退款申请已提交，等待管理员审核", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 管理员审批通过退款
     *
     * @param id 订单ID
     */
    @PutMapping("/approveRefund/{id}")
    public Result<?> approveRefund(@PathVariable Integer id) {
        try {
            ticketOrderService.approveRefund(id);
            return Result.success("退款审批通过", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 管理员驳回退款申请
     *
     * @param id 订单ID
     */
    @PutMapping("/rejectRefund/{id}")
    public Result<?> rejectRefund(@PathVariable Integer id) {
        try {
            ticketOrderService.rejectRefund(id);
            return Result.success("退款申请已驳回", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 取消订单
     *
     * @param id 订单ID
     */
    @PutMapping("/cancel/{id}")
    public Result<?> cancel(@PathVariable Integer id) {
        try {
            ticketOrderService.cancelOrder(id);
            return Result.success("取消成功", null);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 根据用户ID查询订单列表（小程序端我的订单）
     *
     * @param userId 用户ID
     * @param status 订单状态（可选）
     */
    @GetMapping("/myOrders")
    public Result<List<TicketOrder>> myOrders(
            @RequestParam Integer userId,
            @RequestParam(required = false) Integer status) {
        return Result.success(ticketOrderService.findByUserId(userId, status));
    }
}
