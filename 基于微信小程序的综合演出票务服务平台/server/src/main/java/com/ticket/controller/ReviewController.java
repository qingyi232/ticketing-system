package com.ticket.controller;

import com.ticket.entity.Review;
import com.ticket.service.ReviewService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 评价 控制器
 * 提供评价的列表查询、状态切换、删除等接口
 */
@RestController
@RequestMapping("/review")
public class ReviewController {

    @Autowired
    private ReviewService reviewService;

    /**
     * 分页查询评价列表
     *
     * @param activityId 活动ID
     * @param userId     用户ID
     * @param pageNum    页码
     * @param pageSize   每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<Review>> page(
            @RequestParam(required = false) Integer activityId,
            @RequestParam(required = false) Integer userId,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(reviewService.findPage(activityId, userId, pageNum, pageSize));
    }

    /**
     * 根据活动ID查询评价列表（小程序端显示）
     *
     * @param activityId 活动ID
     */
    @GetMapping("/list/{activityId}")
    public Result<List<Review>> listByActivity(@PathVariable Integer activityId) {
        return Result.success(reviewService.findByActivityId(activityId));
    }

    /**
     * 根据ID查询评价详情
     *
     * @param id 评价ID
     */
    @GetMapping("/detail/{id}")
    public Result<Review> detail(@PathVariable Integer id) {
        return Result.success(reviewService.findById(id));
    }

    /**
     * 根据订单ID查询评价（用于判断订单是否已评价）
     *
     * @param orderId 订单ID
     */
    @GetMapping("/checkOrder/{orderId}")
    public Result<Review> checkOrder(@PathVariable Integer orderId) {
        Review review = reviewService.findByOrderId(orderId);
        return Result.success(review);
    }

    /**
     * 新增评价（小程序端提交评价）
     *
     * @param review 评价信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody Review review) {
        try {
            reviewService.add(review);
            return Result.success();
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 切换评价状态（显示/隐藏）
     *
     * @param id 评价ID
     */
    @PutMapping("/toggleStatus/{id}")
    public Result<?> toggleStatus(@PathVariable Integer id) {
        reviewService.toggleStatus(id);
        return Result.success();
    }

    /**
     * 删除评价
     *
     * @param id 评价ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        reviewService.delete(id);
        return Result.success();
    }
}
